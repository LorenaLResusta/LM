#!/usr/bin/env python3
"""Convierte los apuntes HTML (Bootstrap) de fxblascob/lm a contenido Hugo + Relearn.

Uso: python3 -I convert.py SRC DST
- Las lecciones pasan a Markdown en DST/content/<unidad>/<apartado>/index.md
- El resto de ficheros (ejemplos, ejercicios, imágenes, PDF...) se copian tal cual a DST/static/
  manteniendo su ruta, y los enlaces se reescriben como rutas relativas.
"""
import os, re, shutil, subprocess, sys, posixpath, unicodedata
from bs4 import BeautifulSoup, NavigableString, Comment

SRC, DST = sys.argv[1], sys.argv[2]

# (carpeta de la unidad, título, página índice, [(fichero, título)])
UNIDADES = [
    ("ud01-introduccion", "UD1. Introducción a los lenguajes de marcas", "introduccion/index.html", []),
    ("ud02-html", "UD2. HTML", "html/index.html", [
        "html/archivos/01_organizacion.html", "html/archivos/02_etiquetasbasicas.html",
        "html/archivos/03_estructura.html", "html/archivos/04_formato.html",
        "html/archivos/05_hipervinculos.html", "html/archivos/06_multimedia.html",
        "html/archivos/07_listas.html", "html/archivos/08_tablas.html", "html/archivos/09_marcos.html",
        "html/archivos/10_capas.html", "html/archivos/11_formularios.html", "html/archivos/12_extras.html",
        "html/archivos/13_xhtml_html5.html", "html/archivos/16_ejercicios.html",
        "html/archivos/16_ejercicios_resueltos.html", "html/archivos/18_bibliografia.html"]),
    ("ud03-css", "UD3. CSS", "css/index.html", [
        "css/archivos/01_tipos_hojas.html", "css/archivos/02_estructura.html", "css/archivos/03_selectores.html",
        "css/archivos/04_criterios.html", "css/archivos/06_herencia.html",
        "css/archivos/07_Ejemplos_Background.html", "css/archivos/08_Ejemplos_Text.html",
        "css/archivos/09_Ejemplos_Links_Tablas.html", "css/archivos/10_Ejemplos_Imagenes_bordes.html",
        "css/archivos/11_visual.html", "css/archivos/12_flotante.html", "css/archivos/13_Ejemplos_Homepages.html",
        "css/archivos/15_disenyo_adaptativo2.html", "css/archivos/16_bootstrap.html",
        "css/archivos/17_ejercicios.html", "css/archivos/17_ejercicios_r.html"]),
    ("ud04-xml", "UD4. XML", "xml/index.html", [
        "xml/tema02_xml_dtd.html", "xml/tema03_xml_xpath.html",
        "xml/tema03_xml_xpath_ejercicios_tema7_xpath_13.html"]),
    ("ud05-javascript", "UD5. JavaScript", "javascript/index.html", [
        "javascript/archivos/01_introduccion.html", "javascript/archivos/02_funciones.html",
        "javascript/archivos/03_arrays.html", "javascript/archivos/04_dom.html",
        "javascript/archivos/05_eventos.html", "javascript/archivos/06_formularios.html",
        "javascript/archivos/07_ejercicios.html", "javascript/archivos/07_ejercicios_r.html"]),
    ("ud06-php", "UD6. PHP", "php/index.html", [
        "php/archivos/00_primeros_pasos.html", "php/archivos/01_elementos_basicos.html",
        "php/archivos/02_funciones.html", "php/archivos/03_arrays.html", "php/archivos/04_formularios.html",
        "php/archivos/05_redirecciones.html", "php/archivos/06_cookies_sesiones.html",
        "php/archivos/07_ajax.html", "php/archivos/08_poo.html", "php/archivos/09_bd.html",
        "php/archivos/10_ejercicios_r.html"]),
]
LENG = {"ud01": "html", "ud02": "html", "ud03": "css", "ud04": "xml", "ud05": "javascript", "ud06": "php"}
# No se copian a static: páginas del sitio original que se sustituyen por las nuevas
NO_COPIAR = {"index.html", "menu.html", "GEMINI.md", "README.md", "estilos.css", "codigos.js",
             "html/menu.html", "css/menu.html", "xml/menu.html", "javascript/menu.html", "php/menu.html",
             "javascript/avanzado.html"}


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:50].rstrip("-")


def titulo(soup):
    h = soup.find("h1")
    t = h.get_text(" ", strip=True) if h else soup.title.get_text().split("|")[0]
    t = re.sub(r"\s+", " ", t).strip()
    return t


# Mapa: fichero original -> URL nueva (relativa a la raíz del sitio, sin barra inicial)
PAGINAS, ORDEN = {}, []
for ud, tud, idx, fichs in UNIDADES:
    PAGINAS[idx] = ud + "/"
    ORDEN.append((idx, ud, None, 0, tud))
    for w, f in enumerate(fichs, 1):
        s = BeautifulSoup(open(os.path.join(SRC, f), encoding="utf-8"), "lxml")
        t = re.sub(r"^(Tema \d+:|\d+\.?)\s*", "", titulo(s))
        sl = "%02d-%s" % (w, slug(t))
        t = "%d. %s" % (w, t)
        PAGINAS[f] = "%s/%s/" % (ud, sl)
        ORDEN.append((f, ud, sl, w, t))


def reescribir(url, origen, destino):
    """url: enlace en el fichero `origen`; devuelve el enlace desde la página nueva `destino`."""
    if not url or re.match(r"^(#|[a-z][a-z0-9+.-]*:|//)", url, re.I):
        return url
    m = re.match(r"^([^#?]*)([?#].*)?$", url)
    ruta, resto = m.group(1), m.group(2) or ""
    if not ruta:
        return url
    obj = posixpath.normpath(posixpath.join(posixpath.dirname(origen), ruta))
    if obj.startswith(".."):
        return url
    if os.path.isdir(os.path.join(SRC, obj)):
        obj = posixpath.join(obj, "index.html")
    prof = destino.count("/")
    sube = "../" * prof
    if obj in PAGINAS:
        return sube + PAGINAS[obj] + (resto if resto.startswith("#") else "")
    return sube + obj + resto


AVISOS = [("danger", "Cuidado"), ("warning", "Atención"), ("success", "Consejo"), ("info", "Nota"),
          ("primary", "Nota"), ("secondary", "Nota"), ("light", "Nota"), ("dark", "Nota")]


def lenguaje(texto, defecto):
    t = texto.lstrip()
    if t.startswith("<?php"):
        return "php"
    if t.startswith("<?xml") or t.startswith("<!ELEMENT") or t.startswith("<!DOCTYPE") and "ELEMENT" in t:
        return "xml"
    if defecto in ("css", "javascript", "php") and t.startswith("<"):
        return "html"
    if defecto == "html" and re.match(r"^[\w.#:\[\]*,\s>-]+\{", t):
        return "css"
    return defecto


def limpiar(soup, origen, destino, leng):
    raiz = soup.find("main") or soup.body
    for c in raiz.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    for t in raiz.find_all(["nav", "script", "style", "button", "noscript"]):
        t.decompose()
    for t in raiz.select("i.bi, .badge, .visually-hidden, .breadcrumb"):
        t.decompose()
    for a in raiz.select('a.btn[href^="#"]'):
        a.decompose()
    for a in raiz.select('a[href^="#"]'):
        if a.get_text(strip=True) == a["href"]:
            a.decompose()
    for t in raiz.find_all(["span", "strong", "label", "p"]):
        if re.match(r"^Filtrar\b.*:$", t.get_text(strip=True)):
            t.decompose()
    h1 = raiz.find("h1")
    if h1:
        h1.decompose()
    # Avisos de Bootstrap -> citas con título en negrita («**Nota:** …»)
    for al in raiz.select(".alert"):
        cls = " ".join(al.get("class", []))
        pref = next((p for k, p in AVISOS if "alert-" + k in cls), "Nota")
        h = al.find(["h4", "h5", "h6", "strong"])
        bq = soup.new_tag("blockquote")
        p = soup.new_tag("p")
        b = soup.new_tag("strong")
        if h and h.name != "strong":
            b.string = "%s: %s" % (pref, h.get_text(" ", strip=True).rstrip(":"))
            h.decompose()
        elif h and not al.get_text(strip=True).startswith(h.get_text(strip=True)):
            b.string = pref + ":"
        elif h:
            txt = h.get_text(" ", strip=True).rstrip(":")
            b.string = txt + ":" if re.match(r"^(nota|importante|atenci|cuidado|consejo|ejemplo|recuerda|aviso)", txt, re.I) else "%s: %s" % (pref, txt)
            h.decompose()
        else:
            b.string = pref + ":"
        p.append(b)
        bq.append(p)
        for ch in list(al.contents):
            bq.append(ch.extract())
        al.replace_with(bq)
    # Bloques de código: texto plano con su lenguaje
    for pre in raiz.find_all("pre"):
        txt = pre.get_text()
        new = soup.new_tag("pre")
        code = soup.new_tag("code", attrs={"class": "language-" + lenguaje(txt, leng)})
        code.string = txt.strip("\n")
        new.append(code)
        pre.replace_with(new)
    # Enlaces e imágenes
    for a in raiz.find_all("a", href=True):
        a["href"] = reescribir(a["href"], origen, destino)
    for t in raiz.find_all(["img", "iframe", "source", "video", "audio", "embed"], src=True):
        t["src"] = reescribir(t["src"], origen, destino)
    for t in raiz.find_all("object", data=True):
        t["data"] = reescribir(t["data"], origen, destino)
    # Visor de PDF: enlace además del iframe
    for fr in raiz.find_all("iframe"):
        if fr.get("src", "").lower().split("#")[0].endswith(".pdf"):
            p = soup.new_tag("p")
            a = soup.new_tag("a", href=fr["src"])
            a.string = "Abrir el PDF en una pestaña nueva"
            p.append(a)
            fr["style"] = "width:100%;height:80vh;border:1px solid #ccc"
            fr.insert_after(p)
            for ch in list(fr.contents):
                ch.extract()
    # Quitar envoltorios de maquetación
    CONSERVAR = {"form", "iframe", "video", "audio", "object", "svg", "details", "summary", "figure",
                 "input", "select", "textarea", "label", "fieldset", "legend", "option", "kbd", "abbr",
                 "mark", "sub", "sup", "dl", "dt", "dd", "picture", "source", "canvas", "progress", "meter", "output"}
    # Conservar los ids de las tarjetas (destinos de enlaces) pasándolos a su primer encabezado
    HS = ["h1", "h2", "h3", "h4", "h5", "h6"]
    for t in raiz.find_all(["div", "section", "article"], id=True):
        h = t.find(HS)
        if h is not None and not h.get("data-id"):
            h["data-id"] = t["id"]
    for h in raiz.find_all(HS):
        i = h.get("data-id") or h.get("id")
        if i and re.match(r"^[A-Za-z][\w-]*$", i):
            h.append(" \u00a7\u00a7%s\u00a7\u00a7" % i)
    for t in raiz.find_all(["div", "section", "article", "header", "footer", "aside", "span", "main", "small", "font", "center"]):
        if t.find_parent(["pre", "form", "svg"]):
            continue
        t.unwrap()
    for t in raiz.find_all(True):
        if t.name in CONSERVAR or t.find_parent(["form", "svg"]):
            if t.has_attr("class"):
                del t["class"]
            continue
        for at in list(t.attrs):
            if at not in ("href", "src", "alt", "title", "id", "colspan", "rowspan", "class", "start", "type", "width", "height", "data", "style") or (at == "class" and t.name != "code") or (at == "style" and t.name != "iframe"):
                del t[at]
        if t.name in ("h2", "h3", "h4", "h5", "h6") and t.has_attr("id"):
            del t["id"]
    # Encabezados: el más alto pasa a ser h2
    niveles = [int(h.name[1]) for h in raiz.find_all(["h2", "h3", "h4", "h5", "h6"])]
    if niveles:
        d = min(niveles) - 2
        if d > 0:
            for h in raiz.find_all(["h2", "h3", "h4", "h5", "h6"]):
                h.name = "h%d" % max(2, min(6, int(h.name[1]) - d))
    return raiz


def a_markdown(html):
    r = subprocess.run(["pandoc", "-f", "html-native_divs-native_spans", "-t", "gfm-smart", "--wrap=none"],
                       input=html, capture_output=True, text=True, check=True)
    md = r.stdout
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = re.sub(r"^(#{1,6} .*?)[ \t]*\u00a7\u00a7([\w-]+)\u00a7\u00a7[ \t]*$", r"\1 {#\2}", md, flags=re.M)
    md = re.sub(r"\s*\u00a7\u00a7[\w-]+\u00a7\u00a7", "", md)
    md = md.replace("{{", "{{/*{{*/}}") if False else md
    return md.strip() + "\n"


def front(t, w, alias):
    t = t.replace('"', '\\"')
    return '+++\ntitle = "%s"\nweight = %d\naliases = ["/%s"]\n+++\n\n' % (t, w, alias)


os.makedirs(os.path.join(DST, "content"), exist_ok=True)
for f, ud, sl, w, t in ORDEN:
    soup = BeautifulSoup(open(os.path.join(SRC, f), encoding="utf-8"), "lxml")
    destino = PAGINAS[f]
    lead = None
    raiz = limpiar(soup, f, destino, LENG[ud[:4]])
    md = a_markdown(str(raiz))
    if f == "introduccion/index.html":
        md = ("Tema completo para descargar: [PDF](../tema1_introduccion_lm.pdf) · "
              "[ODT editable](../tema1_introduccion_lm.odt)\n\n" + md)
    if sl is None:
        dirp = os.path.join(DST, "content", ud)
        os.makedirs(dirp, exist_ok=True)
        w = int(ud[2:4])
        out = os.path.join(dirp, "_index.md")
        txt = front(t, w, f) + md + "\n## Apartados de la unidad\n\n{{% pages display=\"tree\" %}}\n" \
            if any(x[1] == ud and x[2] for x in ORDEN) else front(t, w, f) + md
    else:
        dirp = os.path.join(DST, "content", ud, sl)
        os.makedirs(dirp, exist_ok=True)
        out = os.path.join(dirp, "index.md")
        txt = front(t, w, f) + md
    open(out, "w", encoding="utf-8").write(txt)

# Ficheros de apoyo a static/
for base, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if d != ".git"]
    for fn in files:
        rel = os.path.relpath(os.path.join(base, fn), SRC).replace(os.sep, "/")
        if rel in NO_COPIAR or rel in PAGINAS:
            continue
        d = os.path.join(DST, "static", rel)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(os.path.join(base, fn), d)
print(len(PAGINAS), "páginas")
