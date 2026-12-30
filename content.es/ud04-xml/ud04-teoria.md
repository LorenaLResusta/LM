---
title: "UD4 · Teoría"
weight: 1
bookToc: true
aliases: ["/xml/tema02_xml_dtd.html", "/xml/tema03_xml_xpath.html", "/xml/index.html"]
---

# UD4 · XML

En esta unidad aprendes a **guardar datos en XML**, a **poner reglas** a esos documentos con una DTD y a **buscar dentro de ellos** con XPath. En ese orden: primero escribir, después validar y al final consultar.

| Apartado | Pregunta que responde |
|---|---|
| [1. El lenguaje XML](#t-00) | ¿Cómo guardo datos para que los entienda cualquier programa? |
| [2. DTD](#t-01) | ¿Cómo compruebo que no falta ni sobra nada? |
| [3. Consultas XPath](#t-02) | ¿Cómo saco solo el dato que necesito? |

## 1. El lenguaje XML {#t-00}

### Qué es XML

**XML** (*eXtensible Markup Language*) es un {{< g "lenguajemarcas" "lenguaje de marcas" >}} como HTML, pero con una diferencia importante: **las etiquetas las inventas tú**. Por eso se dice que es un *metalenguaje*, es decir, un lenguaje que sirve para crear otros lenguajes.

| | HTML | XML |
|---|---|---|
| Para qué sirve | Mostrar información en el navegador | Guardar e intercambiar datos |
| Etiquetas | Ya están decididas (`<td>`, `<p>`…) | Las defines tú (`<animal>`, `<precio>`…) |
| Qué dice la etiqueta | Qué papel tiene en la página | Qué significa el dato |
| Si hay un error | El navegador lo disimula | El programa se detiene y avisa |

Compara estas dos líneas. La primera solo dice que hay una celda de una tabla. La segunda dice que Perro es un animal:

```xml
<td>Perro</td>
<animal>Perro</animal>
```

HTML y XML tienen el mismo antepasado: **SGML**, un estándar internacional para etiquetar documentos. XML es una versión reducida y más fácil de usar, pensada para Internet.

Este es un documento XML completo:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<biblioteca>
  <libro idioma="inglés">
    <titulo>The Hobbit</titulo>
    <autor>J. R. R. Tolkien</autor>
    <editorial>Allen and Unwin</editorial>
  </libro>
  <libro idioma="castellano">
    <titulo>El Quijote</titulo>
    <autor>Miguel de Cervantes</autor>
    <editorial>Alfaguara</editorial>
  </libro>
</biblioteca>
```

Aunque nunca hayas visto XML, lo entiendes: hay una biblioteca con dos libros. Esa es su gran ventaja, que lo leen igual de bien las personas y los programas.

### La familia XML

XML solo define cómo se escriben los datos. Alrededor hay otras tecnologías, cada una con su tarea:

| Tecnología | Para qué sirve |
|---|---|
| **DTD** y **XML Schema** | Poner reglas a un documento: qué elementos lleva y en qué orden |
| **Espacios de nombres** | Mezclar etiquetas de varios vocabularios sin que se confundan |
| **XPath** | Buscar datos dentro de un documento |
| **CSS** y **XSLT** | Mostrar un XML con estilo o transformarlo en otra cosa, por ejemplo HTML |
| **DOM** y **SAX** | Leer un XML desde un programa |

En esta unidad trabajas con DTD y XPath.

### Un documento XML es un árbol

Los elementos se meten unos dentro de otros y forman un **árbol**. Las relaciones se nombran como en una familia:

{{< animacion titulo="De las etiquetas al árbol" alto="250" >}}
nodos:
  - {id: bib, x: 320, y: 32, t: "biblioteca", w: 120, h: 34, c: 1}
  - {id: l1, x: 170, y: 102, t: "libro", w: 90, h: 34, c: 4}
  - {id: l2, x: 470, y: 102, t: "libro", w: 90, h: 34, c: 4}
  - {id: t1, x: 110, y: 172, t: "titulo", w: 90, h: 34, c: 5}
  - {id: a1, x: 230, y: 172, t: "autor", w: 90, h: 34, c: 5}
  - {id: t2, x: 410, y: 172, t: "titulo", w: 90, h: 34, c: 5}
  - {id: a2, x: 530, y: 172, t: "autor", w: 90, h: 34, c: 5}
  - {id: x1, x: 110, y: 226, t: "\"The Hobbit\"", forma: etiqueta, w: 120, h: 28, c: 6}
flechas:
  - {id: f1, de: bib, a: l1, sin: true}
  - {id: f2, de: bib, a: l2, sin: true}
  - {id: f3, de: l1, a: t1, sin: true}
  - {id: f4, de: l1, a: a1, sin: true}
  - {id: f5, de: l2, a: t2, sin: true}
  - {id: f6, de: l2, a: a2, sin: true}
  - {id: f7, de: t1, a: x1, sin: true}
pasos:
  - texto: "Todo documento tiene **un único elemento raíz**. Aquí es `biblioteca`."
    mostrar: [bib]
    resaltar: [bib]
  - texto: "Los dos `libro` son **hijos** de `biblioteca` y **hermanos** entre sí. `biblioteca` es su **padre**."
    mostrar: [l1, l2, f1, f2]
    resaltar: [l1, l2]
  - texto: "Cada `libro` tiene sus propios hijos. `titulo` es **descendiente** de `biblioteca`, y `biblioteca` es su **ancestro**."
    mostrar: [t1, a1, t2, a2, f3, f4, f5, f6]
  - texto: "El **texto** también forma parte del árbol: es hijo del elemento que lo contiene."
    mostrar: [x1, f7]
    resaltar: [x1]
{{< /animacion >}}

### Elementos

Un **elemento** tiene etiqueta de inicio, contenido y etiqueta de fin: `<titulo>El Quijote</titulo>`. Según lo que lleve dentro hay cuatro tipos:

| Tipo | Ejemplo |
|---|---|
| Vacío | `<agotado/>` |
| Solo texto | `<titulo>El Quijote</titulo>` |
| Solo otros elementos | `<libro><titulo>…</titulo><autor>…</autor></libro>` |
| Mixto, texto y elementos | `<frase>Esto es <em>importante</em> de verdad</frase>` |

Reglas para los nombres:

- Empiezan por una letra o por un guion bajo `_`.
- Siguen con letras, números, puntos, guiones o guiones bajos. **Nunca llevan espacios.**
- No pueden empezar por `xml`, en mayúsculas ni en minúsculas.

> [!WARNING]
> **Error típico:** escribir `<precio oferta>` o `<2autor>`. El primero tiene un espacio y el segundo empieza por un número. Escribe `<precio_oferta>` y `<autor2>`.

**¿Cuánto divido la información?** Depende de lo que vayas a hacer con ella. El nombre de una persona se puede guardar entero o por partes:

```xml
<persona>
  <nombre_completo>Juan Martín Fernández Moreno de Vega</nombre_completo>
</persona>

<persona>
  <nombre>Juan Martín</nombre>
  <apellido1>Fernández</apellido1>
  <apellido2>Moreno de Vega</apellido2>
</persona>
```

Si algún día tienes que ordenar por apellido, con la primera opción no podrás. Ante la duda, **divide**: juntar es fácil y separar no.

{{< ilustra id="ud04-elemento" alt="Anatomía de un elemento XML: etiqueta de apertura con el nombre libro, el atributo isbn con su valor entre comillas, el contenido y la etiqueta de cierre." pie="Todo lo que va de la apertura al cierre es el elemento." >}}

### Atributos

Un **atributo** añade información sobre un elemento. Va en la etiqueta de inicio, con la forma `nombre="valor"`:

```xml
<peso unidad="gramos" precision="0.01">5.73</peso>
```

- El valor va **siempre entre comillas**, simples o dobles, aunque sea un número.
- Un elemento puede tener varios atributos y el orden da igual.
- No se puede repetir el mismo atributo en un elemento.

### ¿Elemento o atributo?

Es la duda más frecuente al diseñar un XML. Estas preguntas ayudan:

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿El dato tiene partes dentro? | Elemento |
| ¿Es un texto largo? | Elemento |
| ¿Puede repetirse? | Elemento |
| ¿Es un dato principal, que se va a mostrar? | Elemento |
| ¿Solo matiza a otro dato, como una unidad, un idioma o un código? | Atributo |

En unas transparencias, el título es un elemento, porque se muestra. El tiempo que vas a dedicar a cada una puede ser un atributo, porque solo es una nota para quien presenta.

> [!TIP]
> **Truco de lengua:** el elemento es el *sustantivo* y el atributo es el *adjetivo*. Un `coche` (elemento) puede ser `color="gris"` (atributo). Si sigues dudando, usa un elemento.

### Caracteres especiales

Algunos caracteres tienen un significado propio en XML. Si los necesitas dentro de un texto, escribe su **entidad**:

| Carácter | Entidad | Cuándo es obligatoria |
|---|---|---|
| `<` | `&lt;` | Siempre |
| `&` | `&amp;` | Siempre |
| `>` | `&gt;` | Solo en `]]>`, pero se suele usar siempre |
| `"` | `&quot;` | Dentro de un atributo entre comillas dobles |
| `'` | `&apos;` | Dentro de un atributo entre comillas simples |

```xml
<empresa lema="La &quot;mejor&quot;">Pérez &amp; Hijos</empresa>
```

Si tienes un texto con muchos caracteres especiales, por ejemplo código, usa una **sección CDATA**. Lo que va dentro se toma como texto, sin buscar etiquetas:

```xml
<ejemplo><![CDATA[ if (a < b && b > 0) { return "ok"; } ]]></ejemplo>
```

> [!WARNING]
> **Error típico:** dejar un `&` suelto en una dirección web, como `<web>tienda.com?id=3&color=rojo</web>`. Hay que escribir `&amp;color=rojo`.

### Comentarios e instrucciones de proceso

Los comentarios se escriben como en HTML. No pueden contener dos guiones seguidos y no pueden ir dentro de una etiqueta:

```xml
<!-- Esto es un comentario -->
```

Una **instrucción de proceso** es un mensaje para el programa que lee el documento. Por ejemplo, esta le dice al navegador qué hoja de estilos usar:

```xml
<?xml-stylesheet type="text/css" href="libros.css"?>
```

La primera línea del documento, `<?xml version="1.0" encoding="UTF-8"?>`, se parece mucho, pero se llama **declaración XML**. Indica la versión y la codificación de caracteres.

### Documento bien formado {#sec-bien-formado}

Un documento está **bien formado** cuando cumple las reglas de sintaxis de XML. Repasa esta lista antes de entregar:

1. La declaración `<?xml …?>`, si está, es lo **primero** del fichero, sin espacios ni líneas antes.
2. Hay **un solo elemento raíz** y ningún texto fuera de él.
3. Todo elemento que se abre se cierra: `<a>…</a>` o `<a/>`.
4. Los elementos se cierran en orden inverso al que se abrieron, sin cruzarse.
5. Las mayúsculas cuentan: `<Libro>` no se cierra con `</libro>`.
6. Los valores de los atributos van entre comillas y no hay atributos repetidos.
7. No hay `<` ni `&` sueltos en el texto ni en los atributos.

```xml
<!-- Mal: las etiquetas se cruzan -->
<b><i>Hola</b></i>

<!-- Bien -->
<b><i>Hola</i></b>
```

El programa que lee un XML y avisa de los errores se llama ***parser*** o analizador. Tienes uno en el navegador: abre el fichero `.xml` y, si está bien formado, verás el árbol. Si no, verás el error y la línea.

> [!TIP]
> **Lee siempre el primer error.** En XML un fallo provoca otros detrás. Arregla el primero, guarda y vuelve a abrir el fichero: muchas veces los demás desaparecen.

**Bien formado no significa correcto.** Este ingrediente cumple todas las reglas, pero ¿cuántas patatas hacen falta?

```xml
<Ingrediente>
  <Cantidad unidad="pieza">3</Cantidad>
  <Cantidad unidad="litro">4</Cantidad>
  <Item>Patatas</Item>
</Ingrediente>
```

Para impedir que haya dos cantidades necesitas reglas propias. De eso se ocupa la DTD.

{{< practicaen "ud04-xml/ud04-practicas#p-01" >}}

## 2. DTD {#t-01}

### Para qué sirve una DTD

Una **{{< g "dtd" "DTD" >}}** (*Document Type Definition*) es una lista de reglas para un tipo de documento: qué elementos puede tener, cuántas veces, en qué orden y con qué atributos.

- **Bien formado:** cumple las reglas de XML.
- **Válido:** está bien formado y, además, cumple las reglas de su DTD.

Es como un formulario. Bien formado significa que está escrito con letra legible. Válido significa que has rellenado todas las casillas obligatorias.

Hay lenguajes más completos para lo mismo, como XML Schema (XSD) o RELAX NG. La DTD es la más antigua y la más sencilla.

### Un ejemplo completo

Este documento guarda recetas de cocina. Lo usarás también en el apartado de XPath, así que puedes [descargarlo](https://lorenalresusta.github.io/LM/xml/ficheros/recetas.xml):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE Recetas [
  <!ELEMENT Recetas (Receta+)>
  <!ELEMENT Receta (Nombre, Descripcion?, Ingredientes, Instrucciones?)>
  <!ELEMENT Nombre (#PCDATA)>
  <!ELEMENT Descripcion (#PCDATA)>
  <!ELEMENT Ingredientes (Ingrediente+)>
  <!ELEMENT Ingrediente (Cantidad, Item)>
  <!ELEMENT Cantidad (#PCDATA)>
  <!ATTLIST Cantidad unidad CDATA #REQUIRED>
  <!ELEMENT Item (#PCDATA)>
  <!ATTLIST Item opcional (si|no) "no" vegetariano (si|no) "si">
  <!ELEMENT Instrucciones (Paso+)>
  <!ELEMENT Paso (#PCDATA)>
]>
<Recetas>
  <Receta>
    <Nombre>Tortilla francesa</Nombre>
    <Ingredientes>
      <Ingrediente>
        <Cantidad unidad="pieza">1</Cantidad>
        <Item>Huevos</Item>
      </Ingrediente>
      <Ingrediente>
        <Cantidad unidad="litro">0.1</Cantidad>
        <Item>Aceite</Item>
      </Ingrediente>
    </Ingredientes>
  </Receta>
  <Receta>
    <Nombre>Tortilla de patatas</Nombre>
    <Descripcion>La tortilla de toda la vida.</Descripcion>
    <Ingredientes>
      <Ingrediente>
        <Cantidad unidad="pieza">3</Cantidad>
        <Item>Patata</Item>
      </Ingrediente>
      <Ingrediente>
        <Cantidad unidad="pieza">2</Cantidad>
        <Item>Huevos</Item>
      </Ingrediente>
      <Ingrediente>
        <Cantidad unidad="litro">0.1</Cantidad>
        <Item>Aceite</Item>
      </Ingrediente>
    </Ingredientes>
    <Instrucciones>
      <Paso>Pelar y cortar la patata en rodajas</Paso>
      <Paso>Poner aceite en una sartén</Paso>
      <!-- Y así seguimos... -->
    </Instrucciones>
  </Receta>
</Recetas>
```

Las reglas dicen, línea a línea:

| Declaración | En castellano |
|---|---|
| `Recetas (Receta+)` | Hay una receta o más |
| `Receta (Nombre, Descripcion?, …)` | Nombre obligatorio, descripción opcional, ingredientes obligatorios e instrucciones opcionales, **en ese orden** |
| `Ingrediente (Cantidad, Item)` | Una sola cantidad y un solo nombre de ingrediente |
| `unidad CDATA #REQUIRED` | La cantidad siempre lleva la unidad |
| `opcional (si\|no) "no"` | Si no se dice nada, el ingrediente no es opcional |

### Dónde se escribe

La DTD se une al documento con `<!DOCTYPE>`, justo después de la declaración XML. El nombre que sigue a `DOCTYPE` es siempre **el del elemento raíz**.

**Interna:** las reglas van dentro del propio documento, como en el ejemplo anterior. Es cómoda para practicar, pero solo sirve para ese fichero.

**Externa privada:** las reglas están en un fichero `.dtd` que pueden compartir muchos documentos. Es lo habitual en un proyecto:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE Recetas SYSTEM "recetas.dtd">
<Recetas>
  …
</Recetas>
```

**Externa pública:** con `PUBLIC`, un identificador y una dirección. Se usa con DTD conocidas, como la de XHTML:

```xml
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
  "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
```

> [!WARNING]
> **Error típico:** escribir el `<!DOCTYPE …>` dentro del fichero `.dtd`. En el `.dtd` solo van las reglas (`<!ELEMENT>`, `<!ATTLIST>`, `<!ENTITY>`). El `DOCTYPE` va en el `.xml`.

### Declarar elementos

Hay que declarar **todos** los elementos del documento, uno por uno:

| Contenido | Declaración | Ejemplo válido |
|---|---|---|
| Vacío | `<!ELEMENT agotado EMPTY>` | `<agotado/>` |
| Solo texto | `<!ELEMENT Nombre (#PCDATA)>` | `<Nombre>Tortilla</Nombre>` |
| Una secuencia, en orden | `<!ELEMENT libro (titulo, autor)>` | `<libro><titulo/><autor/></libro>` |
| Una opción entre varias | `<!ELEMENT pago (tarjeta \| efectivo)>` | `<pago><efectivo/></pago>` |
| Mixto | `<!ELEMENT frase (#PCDATA \| em \| strong)*>` | `<frase>Es <em>muy</em> fácil</frase>` |
| Cualquier cosa | `<!ELEMENT nota ANY>` | Evítalo: no pone ninguna regla |

El contenido mixto tiene una forma fija: `#PCDATA` va el primero, las opciones se separan con `|` y todo el grupo lleva un `*`.

### Cuántas veces

Un símbolo detrás del nombre, o de un paréntesis, dice cuántas veces puede aparecer:

| Símbolo | Veces | Ejemplo |
|---|---|---|
| (ninguno) | Exactamente una | `(hijo)` |
| `?` | Cero o una | `(hijo?)` |
| `+` | Una o más | `(hijo+)` |
| `*` | Cero o más | `(hijo*)` |

{{< ilustra id="ud04-cardinalidad" alt="Cuántos hijos admite cada símbolo. Sin símbolo, uno justo. Interrogación, cero o uno. Más, uno o más. Asterisco, cero o más." pie="En línea discontinua, los que pueden faltar." >}}

> [!TIP]
> **Para recordar los símbolos:** `?` es la duda (quizá uno), `+` es sumar (al menos uno) y `*` lo admite todo (cero o los que sean). Son los mismos que en las expresiones regulares.

Se pueden combinar. Con `<!ELEMENT elem (a, (b|c)*, d+, e?)>`:

| Contenido de `elem` | ¿Válido? | Por qué |
|---|---|---|
| `<a/><d/>` | Sí | `b`, `c` y `e` son opcionales |
| `<a/><d/><d/><e/>` | Sí | `d` se puede repetir |
| `<a/><c/><b/><c/><d/>` | Sí | `(b\|c)*` admite cualquier mezcla de `b` y `c` |
| `<a/><b/>` | No | Falta `d`, que debe estar al menos una vez |
| `<a/><b/><d/><c/>` | No | `c` tiene que ir antes que `d` |

### Declarar atributos

```xml
<!ATTLIST elemento atributo tipo valor>
```

Los **tipos** más usados son:

| Tipo | Qué admite | Ejemplo |
|---|---|---|
| `CDATA` | Cualquier texto | `color="azul marino"` |
| `NMTOKEN` | Una palabra, sin espacios | `color="azul-marino"` |
| `NMTOKENS` | Varias palabras separadas por espacios | `colores="blanco negro"` |
| `(a \| b \| c)` | Solo uno de los valores de la lista | `talla="M"` |
| `ID` | Un identificador que no se repite en todo el documento | `matricula="M1234BBB"` |
| `IDREF` | El valor de un `ID` que exista | `coche="M1234BBB"` |
| `IDREFS` | Varios `ID` separados por espacios | `coches="M1234BBB M5678CCC"` |

Y el **valor** indica si es obligatorio:

| Valor | Significado |
|---|---|
| `#REQUIRED` | Es obligatorio |
| `#IMPLIED` | Es opcional |
| `#FIXED "valor"` | Siempre vale eso y no se puede cambiar |
| `"valor"` | Es opcional y, si no se escribe, toma ese valor |

> [!IMPORTANT]
> El último dato no se puede omitir. `<!ATTLIST coche color CDATA>` es un error: tienes que escribir `#REQUIRED`, `#IMPLIED`, `#FIXED` o un valor por defecto.

Varios atributos se declaran juntos:

```xml
<!ELEMENT Item (#PCDATA)>
<!ATTLIST Item
  opcional    (si|no) "no"
  vegetariano (si|no) "si">
```

### ID e IDREF: relacionar datos

Si vienes de bases de datos, ya conoces la idea: `ID` es una **clave primaria** e `IDREF` es una **clave ajena**.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE trafico [
  <!ELEMENT trafico (coche+, multa*)>
  <!ELEMENT coche EMPTY>
  <!ATTLIST coche matricula ID #REQUIRED>
  <!ELEMENT multa (#PCDATA)>
  <!ATTLIST multa coche IDREF #REQUIRED>
]>
<trafico>
  <coche matricula="M1234BBB"/>
  <multa coche="M1234BBB">Exceso de velocidad</multa>
  <multa coche="M1234BBB">Mal aparcado</multa>
</trafico>
```

No puede haber dos coches con la misma matrícula, pero un coche puede tener varias multas. Si una multa apunta a una matrícula que no existe, el documento no es válido.

> [!WARNING]
> **Error típico:** un `ID` no puede empezar por un número. `id="101"` da error, `id="a101"` funciona. Por eso en el ejemplo la matrícula lleva una `M` delante.

### Entidades: no repetir texto

Una **entidad** es una abreviatura. La defines una vez en la DTD y la usas con `&nombre;`:

```xml
<!ENTITY derechos "Copyright 2026, IES La Bici">

<pie>&derechos;</pie>
```

Las entidades `&lt;`, `&gt;`, `&amp;`, `&quot;` y `&apos;` ya vienen definidas.

- **Entidad externa:** el texto está en otro fichero. `<!ENTITY intro SYSTEM "intro.xml">`
- **Entidad de parámetro:** abrevia trozos **de la propia DTD**. Lleva un `%` separado por un espacio al definirla y se usa con `%nombre;`

```xml
<!ENTITY % direccion "calle, numero?, ciudad, cp">
<!ELEMENT alumno (dni, %direccion;)>
<!ELEMENT ies (nombre, %direccion;)>
```

Este último uso, dentro de otra declaración, solo se permite en una DTD **externa**.

> [!CAUTION]
> **Seguridad:** las entidades externas son la puerta de un ataque llamado **XXE**. Quien envía el XML puede pedir que se incluya un fichero del servidor. Si algún día programas una aplicación que recibe XML de fuera, desactiva las entidades externas en el *parser*.

### Validar un documento

Necesitas un *parser* que valide. El navegador **no vale**: solo comprueba si está bien formado.

- En **Linux**, con `xmllint` (paquete `libxml2-utils`):

```bash
xmllint --noout recetas.xml           # ¿está bien formado?
xmllint --noout --valid recetas.xml   # ¿cumple su DTD?
```

- En **Visual Studio Code**, con la extensión *XML* de Red Hat, que subraya los errores mientras escribes.
- En la web, con [xmlvalidation.com](https://www.xmlvalidation.com/).

Si no aparece ningún mensaje, el documento es correcto.

{{< practicaen "ud04-xml/ud04-practicas#p-02" >}}

## 3. Consultas XPath {#t-02}

### Rutas para encontrar datos

**{{< g "xpath" "XPath" >}}** es un lenguaje para señalar partes de un documento XML. Sus expresiones se parecen a las rutas de carpetas de Linux:

| | Ruta | Qué devuelve |
|---|---|---|
| Carpetas | `/home/pepe/docs` | **Una** carpeta |
| XPath | `/Recetas/Receta/Nombre` | **Todos** los nombres de receta |

Esa es la gran diferencia: en una carpeta no puede haber dos ficheros con el mismo nombre, pero en un XML hay muchos elementos iguales y XPath los devuelve todos.

Los ejemplos de este apartado usan [recetas.xml](https://lorenalresusta.github.io/LM/xml/ficheros/recetas.xml), el documento que has visto en el apartado de DTD. Pruébalos con el [tester de XPath](https://www.freeformatter.com/xpath-tester.html) o en la terminal:

```bash
xmllint --xpath '/Recetas/Receta/Nombre' recetas.xml
```

### Los nodos del árbol

XPath ve el documento como un árbol de **nodos**. Estos son los tipos que usarás:

| Nodo | Qué es | Cómo se selecciona |
|---|---|---|
| Raíz | El documento entero, por encima del primer elemento | `/` |
| Elemento | Una etiqueta con su contenido | `Nombre` |
| Atributo | Un atributo de un elemento | `@unidad` |
| Texto | El texto de dentro de un elemento | `text()` |
| Comentario | Un comentario | `comment()` |

> [!IMPORTANT]
> El **nodo raíz** `/` no es lo mismo que el **elemento raíz** `/Recetas`. El primero es el documento completo y el segundo es su primer elemento.

### Cómo se lee una ruta

XPath avanza paso a paso. En cada paso parte de los nodos que ha encontrado en el anterior, que se llaman **nodos de contexto**:

{{< animacion titulo="/Recetas/Receta/Nombre, paso a paso" alto="250" >}}
nodos:
  - {id: ruta, x: 320, y: 24, t: "/", forma: etiqueta, w: 300, h: 28, c: 3}
  - {id: rec, x: 320, y: 82, t: "Recetas", w: 110, h: 34, c: 1}
  - {id: r1, x: 170, y: 148, t: "Receta", w: 100, h: 34, c: 4}
  - {id: r2, x: 470, y: 148, t: "Receta", w: 100, h: 34, c: 4}
  - {id: n1, x: 100, y: 214, t: "Nombre", w: 100, h: 34, c: 5}
  - {id: i1, x: 240, y: 214, t: "Ingredientes", w: 130, h: 34, c: 6}
  - {id: n2, x: 400, y: 214, t: "Nombre", w: 100, h: 34, c: 5}
  - {id: i2, x: 540, y: 214, t: "Ingredientes", w: 130, h: 34, c: 6}
flechas:
  - {id: f1, de: rec, a: r1, sin: true}
  - {id: f2, de: rec, a: r2, sin: true}
  - {id: f3, de: r1, a: n1, sin: true}
  - {id: f4, de: r1, a: i1, sin: true}
  - {id: f5, de: r2, a: n2, sin: true}
  - {id: f6, de: r2, a: i2, sin: true}
pasos:
  - texto: "La primera `/` coloca la búsqueda en el **nodo raíz**, por encima de todo el documento."
    mostrar: [ruta, rec, r1, r2, n1, i1, n2, i2, f1, f2, f3, f4, f5, f6]
  - texto: "`/Recetas` busca entre los hijos y encuentra **un** elemento."
    cambiar: {ruta: "/Recetas"}
    resaltar: [rec]
  - texto: "`/Recetas/Receta` busca los hijos `Receta` y encuentra **dos**. Los dos pasan a ser nodos de contexto."
    cambiar: {ruta: "/Recetas/Receta"}
    resaltar: [r1, r2]
  - texto: "`/Recetas/Receta/Nombre` repite el paso en cada receta. Resultado: **dos** nombres."
    cambiar: {ruta: "/Recetas/Receta/Nombre"}
    resaltar: [n1, n2]
{{< /animacion >}}

Si una ruta **empieza por** `/`, es absoluta y parte del principio del documento. Si no, es relativa y parte del nodo en el que estés.

### Los atajos que más usarás

| Expresión | Qué selecciona | Resultados |
|---|---|---|
| `/Recetas/Receta` | Los hijos `Receta` de `Recetas` | 2 |
| `//Item` | Todos los `Item`, estén donde estén | 5 |
| `//Cantidad/@unidad` | El atributo `unidad` de cada cantidad | 5 |
| `//Nombre/text()` | Solo el texto, sin la etiqueta | 2 |
| `//Receta/*` | Todos los elementos hijos de una receta, se llamen como se llamen | 6 |
| `//Paso/..` | El padre de los pasos | 1 |
| `//Nombre \| //Item` | Une dos búsquedas | 7 |

> [!WARNING]
> **Error típico:** olvidar que las mayúsculas cuentan. `//item` no da ningún error, pero no encuentra nada, porque la etiqueta es `Item`. Un resultado vacío casi siempre es una errata en un nombre.

### Predicados: filtrar

Entre corchetes va una **condición**. Solo se quedan los nodos que la cumplen:

| Expresión | Qué selecciona | Resultados |
|---|---|---|
| `//Ingrediente[Cantidad > 1]` | Ingredientes con cantidad mayor que 1 | 2 |
| `//Ingrediente[Item = 'Aceite']` | Ingredientes que son aceite | 2 |
| `//Cantidad[@unidad = 'litro']` | Cantidades medidas en litros | 2 |
| `//Receta[Descripcion]` | Recetas que **tienen** descripción | 1 |
| `//Receta[not(Descripcion)]` | Recetas que no la tienen | 1 |
| `//Receta[1]` | La primera receta (se empieza a contar en 1) | 1 |
| `//Receta[last()]` | La última receta | 1 |

El predicado filtra el elemento que tiene **justo delante**. Después puedes seguir avanzando: `//Receta[Descripcion]/Nombre` da el nombre de las recetas que tienen descripción.

> [!TIP]
> **Construye la consulta por partes.** Prueba primero `//Ingrediente`, después `//Ingrediente[Cantidad > 1]` y al final `//Ingrediente[Cantidad > 1]/Item`. Si en un paso no sale nada, ya sabes dónde está el fallo.

### Combinar condiciones

| Expresión | Qué selecciona | Resultados |
|---|---|---|
| `//Ingrediente[Cantidad > 1 and Item = 'Patata']` | Se cumplen las dos | 1 |
| `//Ingrediente[Cantidad > 1][Item = 'Patata']` | Lo mismo, con dos filtros seguidos | 1 |
| `//Ingrediente[Item = 'Patata' or Item = 'Aceite']` | Se cumple al menos una | 3 |
| `//Ingrediente[not(Item = 'Patata')]` | No se cumple | 4 |

### Funciones útiles

| Función | Para qué | Ejemplo | Resultado |
|---|---|---|---|
| `count()` | Contar nodos | `count(//Receta)` | 2 |
| `sum()` | Sumar valores | `sum(//Receta[2]//Cantidad[@unidad='pieza'])` | 5 |
| `contains()` | Buscar un trozo de texto | `count(//Nombre[contains(., 'patatas')])` | 1 |
| `starts-with()` | Ver cómo empieza | `count(//Nombre[starts-with(., 'Tortilla')])` | 2 |
| `name()` | El nombre de la etiqueta | `name(/*)` | Recetas |
| `position()` | La posición del nodo | `count(//Paso[position() < 2])` | 1 |

El punto `.` significa *el nodo en el que estoy*.

### Los ejes, la forma larga

Los atajos anteriores son la forma corta de los **ejes**, que dicen en qué dirección moverse por el árbol. Se escriben `eje::nodo`:

| Eje | Dirección | Atajo |
|---|---|---|
| `child::` | Hijos | No se escribe nada: `Receta/Nombre` |
| `descendant::` | Hijos, nietos… | `//` se le parece mucho |
| `attribute::` | Atributos | `@` |
| `self::` | El propio nodo | `.` |
| `parent::` | Padre | `..` |
| `ancestor::` | Padre, abuelo… | No tiene |
| `following-sibling::` | Hermanos que van después | No tiene |
| `preceding-sibling::` | Hermanos que van antes | No tiene |

{{< ilustra id="ud04-ejes" alt="Árbol con el nodo actual en el centro. Hacia arriba están el padre y los antepasados; hacia abajo, los hijos y descendientes; a la izquierda, los hermanos anteriores y a la derecha, los siguientes." pie="Partes del nodo verde: cada eje es una dirección en el árbol." >}}

Los tres últimos son los que de verdad se escriben en forma larga:

| Expresión | Qué selecciona | Resultados |
|---|---|---|
| `//Item[. = 'Patata']/ancestor::Receta/Nombre` | El nombre de la receta que lleva patata | 1 |
| `//Paso[1]/following-sibling::Paso` | Los pasos que van después del primero | 1 |

### Cruzar datos

Un predicado puede contener **otra búsqueda**. Es lo que en SQL harías con una subconsulta. Con el documento de la universidad de las prácticas:

```text
//carrera[@id = //alumno[nombre='Luisa']//carrera/@codigo]/nombre
```

Se lee de dentro hacia fuera: busca el código de la carrera de Luisa y después el nombre de la carrera que tiene ese `id`.

> [!TIP]
> Cuando una consulta se complique, resuelve **primero la de dentro** por separado. Cuando te dé el código correcto, métela entre los corchetes.

{{< practicaen "ud04-xml/ud04-practicas#p-03" "ud04-xml/ud04-practicas#p-04" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD4](/ud04-xml/ud04-juego/): quiz, parejas y caza de errores.

## Material descargable

| Tema | Para imprimir |
|---|---|
| El lenguaje XML | [PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema01_xml_xml.pdf) · [ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema01_xml_xml.odt) |
| DTD | [PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.pdf) · [ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.odt) |
| Consultas XPath | [PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.pdf) · [ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.odt) |

Los PDF son la versión anterior de estos apuntes. Si encuentras alguna diferencia, vale lo que dice esta página.
