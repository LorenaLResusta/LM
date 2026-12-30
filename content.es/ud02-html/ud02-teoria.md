---
title: "UD2 · Teoría"
weight: 1
bookToc: true
aliases: ["/html/archivos/01_organizacion.html", "/html/archivos/02_etiquetasbasicas.html", "/html/archivos/03_estructura.html", "/html/archivos/04_formato.html", "/html/archivos/05_hipervinculos.html", "/html/archivos/06_multimedia.html", "/html/archivos/07_listas.html", "/html/archivos/08_tablas.html", "/html/archivos/09_marcos.html", "/html/archivos/10_capas.html", "/html/archivos/11_formularios.html", "/html/archivos/12_extras.html", "/html/archivos/13_xhtml_html5.html", "/html/archivos/18_bibliografia.html", "/html/index.html"]
---

# UD2 · HTML

Apartados de teoría de la unidad, en orden. Las prácticas de cada apartado están enlazadas al final.

## 1. Organización de un sitio web {#t-01}

### 01. Organización de un sitio web

Esquema y distribución de directorios recomendados para organizar páginas HTML, hojas de estilo {{< g "css" "CSS" >}} e imágenes.

#### Estructura recomendada de carpetas

Un sitio web rara vez está compuesto por una única página. Habitualmente se organiza en múltiples páginas HTML interconectadas mediante {{< g "hipervinculo" "hipervínculos" >}}, acompañadas de recursos estáticos complementarios (imágenes, hojas de estilo CSS, scripts {{< g "javascript" "JavaScript" >}}, vídeos y documentos descargables).

Para facilitar el mantenimiento, la claridad de las rutas relativas y la escalabilidad del proyecto, se emplea una estructura modular de carpetas:

![Estructura de carpetas de un sitio web](https://lorenalresusta.github.io/LM/html/imagenes/estructura_carpetas.png)

Figura 1.1: Esquema jerárquico estándar para proyectos web en el aula.

> [!WARNING]
> **Regla de entrega para el curso**
>
> **Todas las prácticas y proyectos del módulo** deberán ajustarse estrictamente a este esquema de carpetas para garantizar que los enlaces relativos funcionen tanto en local como en los servidores de evaluación y en GitHub Pages.

## 2. Etiquetas Básicas y Estructura Mínima {#t-02}

Un documento HTML es un archivo de texto plano estructurado mediante **{{< g "etiqueta" "etiquetas" >}} (tags)**. Estas etiquetas delimitan los contenidos, definen su jerarquía semántica y comunican al navegador cómo debe interpretar y renderizar la información.

### 1. Anatomía de una etiqueta HTML

La inmensa mayoría de elementos en HTML se componen de:

- **Etiqueta de apertura:** El nombre del elemento entre corchetes angulares, por ejemplo `<p>`.
- **Contenido:** El texto, imagen u otros elementos secundarios que van dentro.
- **Etiqueta de cierre:** Idéntica a la de apertura pero precedida de una barra inclinada: `</p>`.

```html
<p class="destacado">Aprender HTML semántico es el primer paso.</p>
```

En este ejemplo, `<p class="destacado">` es la etiqueta de apertura con un atributo, el texto es el contenido y `</p>` es la etiqueta de cierre.

> [!NOTE]
> **Elementos vacíos (Void Elements)**
>
> Algunas etiquetas no tienen contenido textual ni etiqueta de cierre independiente. Se denominan elementos vacíos o auto-cerrados. Ejemplos habituales: `<meta>`, `<link>`, `<img>`, `<br>`, `<hr>` y `<input>`. En el estándar actual no es necesario añadirles la barra final de cierre (como `/>` de XHTML), aunque sigue siendo válida.

### 2. Plantilla mínima de un documento HTML5

Todo documento web profesional debe seguir una estructura estandarizada que garantiza su correcto procesamiento en motores de búsqueda, navegadores móviles y lectores de pantalla:

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Breve descripción para buscadores (SEO)">
    <title>Mi primera página web</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>

    <h1>Bienvenido al curso de LMSGI</h1>
    <p>Este es el contenido visible del documento.</p>

</body>
</html>
```

#### Desglose de los elementos estructurales

| Elemento / Declaración       | Función y buenas prácticas                                                                                                                                                                                                                          |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `<!DOCTYPE html>`            | Informa al navegador de que el documento se procese bajo el estándar actual (**HTML Living Standard / HTML5**). Activa el modo de renderizado estándar (*Standards Mode*) evitando errores de compatibilidad antiguos (*Quirks Mode*).              |
| `<html lang="es">`           | Elemento raíz de toda la página. El atributo `lang` declara el idioma primario del contenido, esencial para que los lectores de pantalla utilicen la voz y pronunciación correctas y para la indexación geográfica en buscadores.                   |
| `<head>`                     | Contiene la **metainformación** del documento: juego de caracteres, viewport móvil, título, enlaces a hojas de estilo externas y scripts. Su contenido (salvo el título) **no se representa visualmente** en el lienzo de la página.                |
| `<meta charset="UTF-8">`     | Especifica la codificación universal **UTF-8**. Permite escribir directamente acentos, eñes y cualquier carácter internacional sin recurrir a códigos de escape.                                                                                    |
| `<meta name="viewport" ...>` | Imprescindible para el **diseño web adaptativo (Responsive Web Design)**. Le indica al navegador móvil que ajuste el ancho de la página a la pantalla del dispositivo (`width=device-width`) con una escala inicial del 100% (`initial-scale=1.0`). |
| `<title>`                    | Establece el nombre de la página que aparece en la pestaña del navegador, en los marcadores de favoritos y como enlace principal en los resultados de Google.                                                                                       |
| `<body>`                     | Aloja todos los contenidos que el usuario ve y experimenta: encabezados, párrafos, imágenes, tablas, enlaces, vídeos y formularios.                                                                                                                 |

##### Nota histórica: La simplificación del DOCTYPE

En las versiones anteriores (HTML 4.01 y XHTML 1.0), los documentos requerían declarar complejas **DTDs (Document Type Definitions)** con URLs externas kilométricas como `<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">` o `Strict`. El consorcio WHATWG y el {{< g "w3c" "W3C" >}} eliminaron toda esta complejidad con la llegada de {{< g "html5" "HTML5" >}}, adoptando el universal y directo `<!DOCTYPE html>`, que es reconocido y compatible con el 100% de los navegadores existentes.

### 3. Atributos: Parámetros clave-valor y booleanos

Los atributos proporcionan información adicional a las etiquetas y siempre se declaran dentro de la **etiqueta de apertura**:

- **Atributos estándar (Clave = "Valor"):** Asocian un valor entrecomillado a un parámetro. Por ejemplo, `href="index.html"` o `id="menu-principal"`.

- **Atributos booleanos:** Su sola presencia en la etiqueta activa la propiedad, sin necesidad de asignarles valor. Por ejemplo, en un {{< g "formulario" "formulario" >}}:

  ``` html
  <input type="text" name="nombre" required autofocus>
  <button type="submit" disabled>Enviar</button>
  ```

  Los atributos `required`, `autofocus` y `disabled` son booleanos nativos de HTML.

### 4. Codificación UTF-8 y Entidades de Caracteres

Antiguamente, cuando se utilizaban codificaciones limitadas como ASCII o ISO-8859-1, era obligatorio sustituir las letras con acento por códigos especiales (por ejemplo, escribir `&aacute;` para la *á* o `&ntilde;` para la *ñ*).

> [!TIP]
> **Buenas prácticas con {{< g "unicode" "UTF-8" >}}**
>
> Al declarar `<meta charset="UTF-8">` y guardar tu archivo en formato UTF-8 (el valor por defecto en editores modernos como VS Code), **puedes y debes escribir las tildes, eñes, diéresis y emojis directamente con tu teclado**. El código resulta mucho más limpio, fácil de leer y editar.

#### ¿Cuándo siguen siendo necesarias las entidades?

Las entidades de caracteres son indispensables en dos situaciones concretas:

1.  **Caracteres reservados por la sintaxis de HTML:** Si escribes `<` o `>` en un párrafo, el navegador creerá que estás abriendo una etiqueta. Debes sustituirlos por su entidad correspondiente.
2.  **Símbolos tipográficos o comerciales especiales:** Derechos de autor, marcas registradas o espacios indivisibles.

| Carácter  | Nombre de Entidad | Entidad Numérica | Uso habitual y descripción                                                                            |
|-----------|-------------------|------------------|-------------------------------------------------------------------------------------------------------|
| \<        | `&lt;`            | `&#60;`          | Menor que (*less than*). Obligatorio para mostrar código HTML como texto.                             |
| \>        | `&gt;`            | `&#62;`          | Mayor que (*greater than*). Cierre de etiqueta en ejemplos.                                           |
| &         | `&amp;`           | `&#38;`          | Ampersand o 'y'. Debe escaparse para no confundir al motor de análisis.                               |
| "         | `&quot;`          | `&#34;`          | Comillas dobles rectas (útil dentro de cadenas de atributos).                                         |
| '         | `&apos;`          | `&#39;`          | Comilla simple o apóstrofo.                                                                           |
| ©         | `&copy;`          | `&#169;`         | Símbolo de Copyright (pie de página de derechos reservados).                                          |
| ®         | `&reg;`           | `&#174;`         | Marca registrada (Registered trademark).                                                              |
| €         | `&euro;`          | `&#8364;`        | Símbolo oficial del Euro.                                                                             |
| (espacio) | `&nbsp;`          | `&#160;`         | Espacio de no separación (*Non-breaking space*). Evita saltos de línea indeseados entre dos palabras. |

### 5. Comentarios en el código fuente

Los comentarios permiten incluir explicaciones y recordatorios entre el código que **no se muestran en el navegador**:

``` html
<!-- Esto es un comentario de una sola línea -->

<!--
    Los comentarios también pueden ocupar
    múltiples líneas para documentar bloques
    complejos de nuestro código.
-->
```

------------------------------------------------------------------------

#### Validación oficial del código HTML

El consorcio W3C mantiene el servicio gratuito **Nu Html Checker** en <https://validator.w3.org/nu/>.

Permite validar páginas introduciendo su dirección URL, subiendo el archivo o pegando el código fuente directamente. Un documento bien validado garantiza máxima compatibilidad, accesibilidad y rendimiento.

![HTML Válido W3C](https://lorenalresusta.github.io/LM/html/imagenes/validhtml.png)

> [!TIP]
> **No memorices la plantilla.** En VS Code escribe `!` en un fichero `.html` vacío y pulsa Tab: aparece entera. Dedica el esfuerzo a entender para qué sirve cada línea.

## 3. Estructura del Texto y Flujo de Documento {#t-03}

El texto es el componente esencial de la Web. En HTML, el texto no se diseña arbitrariamente, sino que se dota de significado y estructura semántica para que navegadores, motores de búsqueda y lectores de pantalla lo comprendan y presenten adecuadamente.

#### 1. Elementos de bloque frente a elementos de línea

Todos los elementos visuales de HTML pertenecen fundamentalmente a dos categorías de comportamiento en el flujo normal de la página:

##### Elementos de Bloque (Block)

- Comienzan siempre en una **nueva línea** (salto de línea implícito antes y después).
- Por defecto ocupan el **100% del ancho disponible** en su contenedor padre.
- Pueden contener elementos de línea y otros elementos de bloque.
- **Ejemplos:** `<p>`, `<h1>...<h6>`, `<div>`, `<header>`, `<nav>`, `<section>`, `<article>`, `<ul>`, `<li>`.

##### Elementos de Línea (Inline)

- Se posicionan **uno tras otro en la misma línea** de texto, adaptándose al flujo natural de lectura.
- Solo ocupan el **ancho estrictamente necesario** para su contenido.
- No inician un salto de línea y no deben contener elementos de bloque.
- **Ejemplos:** `<a>`, `<strong>`, `<em>`, `<span>`, `<code>`, `<img>`.

#### 2. El colapso de espacios en blanco (Whitespace Collapsing)

Si abres un editor de código y pulsas 5 veces la barra espaciadora o 3 veces la tecla *Enter* entre dos palabras, observarás que el navegador **colapsa todo ese espacio en un único espacio simple**:

``` html
<p>Este         texto        tiene         muchos        espacios
y varios
saltos de
línea en el código.</p>
```

**Resultado en el navegador:**

Este texto tiene muchos espacios y varios saltos de línea en el código.

Este comportamiento es una ventaja: permite indentar y tabular el código fuente para que sea legible por programadores sin desconfigurar la apariencia final.

#### 3. Párrafos con `<p>`

El párrafo es la unidad semántica básica de texto continuo. Se define con la {{< g "etiqueta" "etiqueta" >}} `<p>...</p>`. Cada párrafo crea automáticamente separación visual respecto al siguiente:

``` html
<p>HTML5 ofrece elementos semánticos que dan sentido al contenido.</p>
<p>CSS se encarga de la estética visual, colores, espaciados y tipografía.</p>
```

{{< g "html5" "HTML5" >}} ofrece elementos semánticos que dan sentido al contenido.

{{< g "css" "CSS" >}} se encarga de la estética visual, colores, espaciados y tipografía.

#### 4. Texto preformateado: `<pre>` y `<code>`

Cuando necesites mostrar texto exactamente tal y como está escrito en el archivo (respetando múltiples espacios, tabulaciones y saltos de línea sin colapso), se utiliza la etiqueta `<pre>`. Si además contiene código fuente, se combina con `<code>`:

``` html
<pre><code>function saludar(nombre) {
    // Los espacios y sangrías se respetan exactamente
    console.log("Hola " + nombre);
}</code></pre>
```

``` html
function saludar(nombre) {
    // Los espacios y sangrías se respetan exactamente
    console.log("Hola " + nombre);
}
```

#### 5. Saltos de línea forzados: `<br>`

La etiqueta `<br>` (*break*) introduce un salto de línea sin iniciar un nuevo párrafo.

> [!WARNING]
> **Regla de oro: ¿Cuándo usar y cuándo NO usar \<br\>?**
>
> **Uso correcto:** En contenidos donde el salto de línea es intrínseco al texto y no representa un párrafo independiente, como estrofas poéticas o direcciones postales.  
> **Uso incorrecto:** **Nunca utilices múltiples \<br\>\<br\> para crear separación o margen entre elementos.** El espaciado visual es competencia exclusiva de CSS (márgenes y paddings).

``` html
<p>
    Calle Mayor, 12, 3º B<br>
    46002 Valencia<br>
    España
</p>
```

#### 6. Jerarquía semántica de encabezados: `<h1>` a `<h6>`

Los encabezados (*headings*) estructuran la jerarquía lógica del documento en secciones y subsecciones. Hay 6 niveles disponibles, desde `<h1>` (máxima importancia) hasta `<h6>` (mínima importancia):

## Encabezado de Nivel 1 (\<h1\>)

### Encabezado de Nivel 2 (\<h2\>)

#### Encabezado de Nivel 3 (\<h3\>)

#### Encabezado de Nivel 4 (\<h4\>)

##### Encabezado de Nivel 5 (\<h5\>)

##### Encabezado de Nivel 6 (\<h6\>)

##### Buenas prácticas de accesibilidad y SEO con encabezados:

- **Un único \<h1\> principal por página:** Debe resumir con precisión el tema global del documento.
- **No saltarse niveles en la jerarquía:** No saltes de un `<h1>` directamente a un `<h3>`; desciende de forma ordenada (`h1` → `h2` → `h3`).
- **No usar encabezados para agrandar texto:** Usa encabezados únicamente por su valor estructural. Si quieres texto más grande por motivos visuales, usa clases de CSS (ej. `fs-1` o `font-size`), no etiquetas de encabezado.

#### 7. Ruptura temática semántica: `<hr>`

Históricamente, la etiqueta `<hr>` (*horizontal rule*) se usaba como una línea divisoria decorativa. En la semántica moderna de HTML5, representa una **ruptura temática entre párrafos** (un cambio de escena en una narración, un cambio de tema o una transición en un artículo):

``` html
<p>La expedición partió a primera hora de la mañana cruzando el valle.</p>

<!-- Ruptura temática: cambio temporal o de escena -->
<hr>

<p>Tres días más tarde, el campamento base divisaba la cumbre.</p>
```

La expedición partió a primera hora de la mañana cruzando el valle.

------------------------------------------------------------------------

Tres días más tarde, el campamento base divisaba la cumbre.

#### Ejercicio 1: Estructura del texto

Aplica lo aprendido sobre párrafos, encabezados jerárquicos y saltos de línea para maquetar un texto estructurado.

[Ir al Ejercicio 1](/ud02-html/ud02-practicas/)

## 4. Formato del Texto y Semántica en Línea {#t-04}

En el desarrollo web moderno, **HTML aporta significado semántico** mientras que **{{< g "css" "CSS" >}} define la apariencia estética** (fuentes, tamaños y colores). En este tema aprenderás a utilizar las {{< g "etiqueta" "etiquetas" >}} de texto en línea de {{< g "html5" "HTML5" >}} según su propósito real.

### 1. Negrita e Importancia: `<strong>` vs `<b>`

Aunque visualmente ambos elementos ponen el texto en negrita por defecto en la mayoría de navegadores, **tienen significados semánticos completamente distintos**:

#### \<strong\> (Importancia semántica)

Indica que el texto tiene una **importancia seria, urgencia o gravedad**. Los lectores de pantalla para personas con discapacidad visual cambian el tono de voz para remarcar esta advertencia.

```html
<p><strong>Atención:</strong> Guarde su trabajo.</p>
```

#### \<b\> (Resalte estilístico)

Llama la atención visual sobre una palabra clave o nombre propio **sin conferirle mayor importancia semántica**. No altera el tono de los lectores de pantalla.

```html
<p>El nuevo modelo <b>Aero-X</b> ya está disponible.</p>
```

### 2. Cursiva y Énfasis: `<em>` vs `<i>`

De igual manera, la cursiva o itálica tiene dos dimensiones en HTML5:

#### \<em\> (Énfasis entonativo)

Representa un **énfasis vocal que altera el significado** de una oración según la palabra destacada:

```html
<p>Yo <em>no</em> dije que vinieras hoy.</p>
```

#### \<i\> (Voz o tono alternativo)

Aplica cursiva a expresiones en **idiomas extranjeros** (*ad hoc*, *software*), términos técnicos, pensamientos de personajes o nombres científicos (*Homo sapiens*).

```html
<p>El término <i>online</i> es de uso común.</p>
```

### 3. Resaltado, correcciones y letra pequeña

| Etiqueta          | Propósito semántico                                                                           | Ejemplo en código                                 | Resultado visual                   |
|-------------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------|------------------------------------|
| `<mark>`          | Texto resaltado o destacado por relevancia en el contexto (efecto marcador fluorescente).     | `<mark>aprobado</mark>`                           | <span class="mark">aprobado</span> |
| `<s>`             | Contenido que ya **no es exacto o vigente**, como un precio antiguo rebajado.                 | `Antes <s>50€</s> 29€`                            | Antes ~~50€~~ 29€                  |
| `<del>` y `<ins>` | Edición y revisión de documentos: `<del>` representa texto eliminado e `<ins>` texto añadido. | `<del>Lunes</del> <ins>Martes</ins>`              | ~~Lunes~~ <u>Martes</u>            |
| `<small>`         | Comentarios secundarios, descargos de responsabilidad legal, licencias y avisos de copyright. | `<small>Términos legales</small>`                 | Términos legales                   |
| `<abbr>`          | Abreviaturas y siglas. El atributo `title` ofrece la descripción completa al pasar el ratón.  | `<abbr title="Cascading Style Sheets">CSS</abbr>` | CSS                                |
| `<sub>`           | Subíndice tipográfico para fórmulas químicas y matemáticas.                                   | `H<sub>2</sub>O`                                  | H<sub>2</sub>O                     |
| `<sup>`           | Superíndice tipográfico para potencias matemáticas u ordinales.                               | `x<sup>2</sup> + 1<sup>er</sup>`                  | x<sup>2</sup> + 1<sup>er</sup>     |

### 4. Términos técnicos y código: `<code>`, `<kbd>` y `<samp>`

HTML5 dispone de etiquetas específicas para documentación de informática y desarrollo:

- `<code>`: Fragmento de código fuente o nombre de variable en línea (ej. `let contador = 0;`).
- `<kbd>`: Representa una tecla o atajo del teclado que el usuario debe pulsar (ej. <span class="kbd">Ctrl</span> + <span class="kbd">C</span> para copiar).
- `<samp>`: Muestra una salida literal o mensaje generado por un programa o terminal (ej. `404 Not Found`).

Pulsa <span class="kbd">Ctrl</span> + <span class="kbd">S</span> para guardar la función `calcularTotal()`. Si hay un error, la consola devolverá `ReferenceError: x is not defined`.

### 5. Etiquetas obsoletas del pasado (y su sustitución con CSS)

En las primeras versiones de HTML no existía CSS, por lo que se inventaron etiquetas de presentación puramente visuales. **Hoy en día están 100% obsoletas y prohibidas en HTML5**, ya que violan el principio de separación de capas:

| Etiqueta Obsoleta                          | ¿Por qué no debe usarse?                                      | Equivalente moderno recomendado                                                                                   |
|--------------------------------------------|---------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| `<font color="red" size="5" face="Arial">` | Mezcla estilos visuales de tamaño, fuente y color en el HTML. | Usar **CSS**: `color: red; font-size: 1.5rem; font-family: Arial;` o clases utilitarias (ej. `text-danger fs-4`). |
| `<center>`                                 | Forzaba el centrado visual de cualquier elemento.             | En texto: CSS `text-align: center` (o clase `text-center`). En cajas: `margin: auto` (o clase `mx-auto`).         |
| `<tt>`                                     | Intentaba simular un teletipo mecánico de los años 80.        | Usar `<code>` para código o la clase CSS `font-monospace`.                                                        |
| `<big>`                                    | Incrementaba artificialmente el tamaño de fuente.             | Usar CSS `font-size` o clases de tamaño tipográfico de Bootstrap (`fs-1` a `fs-6`).                               |
| `<strike>`                                 | Tachaba texto sin valor semántico.                            | Usar `<s>` (si ya no aplica) o `<del>` (si fue eliminado en edición).                                             |

#### Definición de colores en el desarrollo web

Aunque la etiqueta `<font>` ya no se utiliza, la forma en que los navegadores interpretan los colores se mantiene idéntica en CSS: mediante **nombres oficiales en inglés** (ej. `red`, `navy`, `teal`), **códigos hexadecimales** (ej. `#FF0000` para rojo, `#008000` para verde) o funciones modernas (`rgb()`, `hsl()`).

![Nombres de colores web oficiales](https://lorenalresusta.github.io/LM/html/imagenes/colores.png)

#### Ejercicio 2: Formato y semántica de texto

Aplica las etiquetas semánticas de énfasis (`strong`, `em`), resaltado (`mark`), subíndices, superíndices y abreviaturas.

[Ir al Ejercicio 2](/ud02-html/ud02-practicas/)

## 5. Hipervínculos y Navegación Web {#t-05}

El hipertexto es el pilar fundacional de la World Wide Web. Los {{< g "hipervinculo" "hipervínculos" >}} permiten a los usuarios saltar de un documento a otro, navegar entre secciones internas, descargar recursos o comunicarse por correo electrónico y teléfono.

### 1. La etiqueta de ancla: `<a>`

Los enlaces se crean con el elemento `<a>` (*Anchor*) y su atributo obligatorio `href` (*Hypertext Reference*):

``` html
<a href="https://www.w3.org">Visitar el sitio oficial del W3C</a>
```

En {{< g "html5" "HTML5" >}}, el elemento `<a>` puede envolver no solo texto, sino también imágenes, listas completas o bloques enteros de contenido (tarjetas):

``` html
<!-- Envolver una tarjeta o imagen completa en un enlace -->
<a href="perfil.html" class="text-decoration-none text-dark">
    <img src="avatar.jpg" alt="Foto de perfil">
    <h4>Juan Pérez</h4>
    <p>Ver perfil completo →</p>
</a>
```

### 2. Tipos de rutas web: Absolutas frente a Relativas

{{< ilustra id="ud02-rutas" alt="Árbol de carpetas: raíz con index.html, la carpeta paginas con contacto.html y la carpeta imagenes con logo.png. Desde contacto.html, para llegar al logo se sube un nivel con dos puntos y se baja a imagenes. Desde index.html basta con bajar." pie="Dos puntos (..) suben una carpeta. Sigue la flecha desde contacto.html." >}}

#### Rutas Absolutas (URLs Externas)

Apuntan a un recurso independiente en Internet. Incluyen siempre el protocolo seguro (`https://`), el dominio y la ruta completa:

```html
<a href="https://developer.mozilla.org/es/">MDN Web Docs</a>
```

#### Rutas Relativas (Navegación Interna)

Apuntan a archivos dentro de nuestro propio sitio web tomando como referencia la posición del documento actual:

```html
<a href="contacto.html">Misma carpeta</a><br>
<a href="../index.html">Carpeta superior</a>
```

> [!WARNING]
> **¡Error grave de principiante: Rutas locales de disco!**
>
> **Nunca utilices rutas de disco local** como `C:\Users\alumno\pagina.html` o `file:///home/...`. Esos enlaces solo funcionarán en tu ordenador personal y **fallarán inmediatamente** al subir la web a un servidor o a GitHub Pages. Usa siempre rutas relativas limpias.

### 3. El atributo `target` y seguridad con `rel="noopener"`

El atributo `target` define dónde debe abrirse el documento de destino:

- `target="_self"` (Por defecto): Abre la página en la pestaña actual reemplazando la vista.
- `target="_blank"`: Abre el enlace en una **nueva pestaña o ventana** del navegador.

##### Seguridad web: Vulnerabilidad Reverse Tabnabbing

Al utilizar `target="_blank"` hacia páginas externas, la página abierta adquiere acceso al objeto `window.opener` de tu pestaña, pudiendo redirigir a tus usuarios a sitios fraudulentos de phishing.  
**Solución obligatoria:** Añade siempre `rel="noopener noreferrer"`:

```html
<a href="https://sitioexterno.com" target="_blank" rel="noopener noreferrer">Enlace seguro</a>
```

### 4. Anclas internas y navegación por identificador (`id`)

Es habitual crear enlaces que salten a una sección específica dentro de una página extensa (como un índice de contenidos o un botón "Volver arriba"):

##### Paso 1: Identificar el destino con `id`

Asigna un atributo `id` único al encabezado o sección de destino:

``` html
<h2 id="seccion-contacto">Contacto</h2>
```

##### Paso 2: Crear el enlace con almohadilla `#`

En el atributo `href`, escribe el carácter `#` seguido del ID:

``` html
<a href="#seccion-contacto">Ir a Contacto</a>
```

> [!NOTE]
> **Nota: El viejo \<a name\> está obsoleto**
>
> En HTML 4 era necesario escribir {{< g "etiqueta" "etiquetas" >}} vacías como `<a name="ancla"></a>`. En HTML5, **cualquier elemento de la página** (un `<h2>`, `<section>` o `<article>`) con un `id` es automáticamente un ancla accesible.

### 5. Protocolos especiales: Correo, Teléfono y Descarga forzada

El atributo `href` no solo acepta páginas web, sino también esquemas de protocolo de comunicación directa:

| Protocolo / Atributo      | Ejemplo en código                                           | Comportamiento en el dispositivo                                                                     |
|---------------------------|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **Correo (`mailto:`)**    | `<a href="mailto:info@ies.es">Escríbenos</a>`               | Abre el cliente de correo predeterminado (Outlook, Gmail, Thunderbird) con el destinatario listo.    |
| **Teléfono (`tel:`)**     | `<a href="tel:+34960000000">Llamar al centro</a>`           | En smartphones y tablets, abre directamente el marcador para realizar una llamada con un solo toque. |
| **Descarga (`download`)** | `<a href="guia.pdf" download="Guia_HTML.pdf">Bajar PDF</a>` | Fuerza la descarga inmediata del archivo en disco en lugar de abrirlo en el visor del navegador.     |

### 6. Accesibilidad en enlaces (Criterios WCAG)

Un enlace accesible debe tener un **texto descriptivo y significativo** por sí mismo:

- Mala práctica: `<p>Para ver nuestro horario, haz <a href="horarios.pdf">clic aquí</a>.</p>` (Si un lector de pantalla lee solo la lista de enlaces, leerá "clic aquí", sin saber a qué conduce).
- Buena práctica: `<p>Consulta el <a href="horarios.pdf">horario escolar en PDF</a>.</p>`

#### Prácticas recomendadas de este tema

#### Ejercicio 3: Rutas relativas y absolutas

Construcción de un árbol de navegación enlazando documentos externos e internos.

[Ir al Ejercicio 3 →](/ud02-html/ud02-practicas/)

#### Ejercicio 4: Navegación interna con anclas

Maquetación de un índice de contenidos que salte a secciones identificadas por ID.

[Ir al Ejercicio 4 →](/ud02-html/ud02-practicas/)

> [!WARNING]
> **Error típico:** «en mi ordenador se ve y en internet no». Casi siempre es por las mayúsculas: Windows no distingue `Foto.JPG` de `foto.jpg`, pero el servidor sí. Usa siempre minúsculas y sin espacios.

## 6. Imágenes en la Web {#t-06}

### 06. Imágenes en la Web

Inserción con `<img>`, formatos web modernos (JPEG, PNG, WebP, SVG, AVIF), accesibilidad con `alt`, optimización con `loading="lazy"`, `<figure>`, `<picture>` y mapas de imágenes.

#### 1. Inserción básica: La etiqueta \<img\>

La {{< g "etiqueta" "etiqueta" >}} `<img>` permite incrustar recursos gráficos en una página web. Es un **elemento vacío** (*void element*) que **no tiene etiqueta de cierre** (no existe `</img>`).

En el modelo de maquetación HTML, se clasifica tradicionalmente como un **elemento de reemplazo en línea** (*inline replaced element*): fluye en el texto como una palabra, pero sus dimensiones intrínsecas (ancho y alto) determinan su caja visual.

##### Sintaxis moderna recomendada en HTML5:

``` html
<img src="imagenes/logotipo.webp" 
     alt="Logotipo oficial de la empresa" 
     width="400" 
     height="120" 
     loading="lazy">
```

| Atributo                              | Tipo / Valor            | Función y Buenas Prácticas Modernas                                                                                                                                                      |
|---------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `src`                                 | URL relativa o absoluta | **Obligatorio.** Indica la ruta donde se encuentra el archivo de imagen. Puede ser local (p. ej. `imagenes/foto.jpg`) o remota (URL completa con `https://`).                            |
| `alt`                                 | Texto descriptivo       | **Obligatorio para la accesibilidad (WCAG).** Texto alternativo leído por los lectores de pantalla para personas con discapacidad visual y mostrado si la imagen falla al cargar.        |
| `width` / `height`                    | Entero (en píxeles)     | Dimensiones intrínsecas. En HTML5 **no llevan unidades ni '%'** (se escriben como `width="800"`). Permiten al navegador reservar el espacio exacto y evitar saltos de maquetación (CLS). |
| `loading`                             | `lazy` \| `eager`       | Optimización nativa de rendimiento. `loading="lazy"` pospone la descarga hasta que el usuario se acerca a ella haciendo scroll.                                                          |
| `title`                               | Cadena de texto         | Muestra un cuadro emergente (*tooltip*) informativo al pasar el cursor por encima en navegadores de escritorio. No reemplaza a `alt`.                                                    |
| `align`, `border`, `hspace`, `vspace` | Valores obsoletos       | . Están totalmente desaconsejados; la alineación, bordes y espaciados deben gestionarse siempre mediante CSS.                                                                            |

#### 2. La regla de oro del atributo `alt` (Accesibilidad WCAG)

El atributo `alt` nunca debe omitirse. Sin embargo, su valor depende del **propósito semántico** de la imagen:

Imagen Informativa o Funcional

Si la imagen aporta información, contexto relevante o ilustra un paso importante, **describe con precisión su mensaje o función**:

``` html
<!-- Correcto: Describe el contenido -->
<img src="grafico_ventas_2025.png" 
     alt="Gráfico de barras: incremento del 15% en ventas durante 2025">
```

Evita redundancias como *"Foto de..."* o *"Imagen de..."*, ya que los lectores de pantalla ya anuncian al usuario que se trata de un elemento gráfico.

Imagen Puramente Decorativa

Si la imagen es solo adorno visual (fondos, líneas divisorias, iconos repetitivos decorativos), debe llevar un **`alt` vacío explícito**:

``` html
<!-- Correcto: alt vacío para imágenes decorativas -->
<img src="adorno_floral.svg" alt="" role="presentation">
```

Con `alt=""` el lector de pantalla ignora silenciosamente la imagen decorativa. Si omites el atributo por completo, el lector leerá la ruta cruda del archivo (p. ej. *"adorno_floral punto ese uve ge"*), empeorando la experiencia del usuario.

#### 3. Formatos de imagen en la Web actual

Elegir el formato adecuado es vital para optimizar el peso de la página y garantizar tiempos de carga rápidos:

| Formato        | Extensión       | Tipo                        | Transparencia   | Uso principal recomendado                                                                                                                                   |
|----------------|-----------------|-----------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| (Estándar Web) | `.webp`         | Raster (Con y sin pérdidas) | Sí              | **Formato estrella actual.** Desarrollado por Google. Reduce entre un 25% y 35% el peso frente a JPEG o PNG con idéntica calidad visual.                    |
| (Vectorial)    | `.svg`          | Vectorial (XML)             | Sí              | **Logotipos, iconos e ilustraciones técnicas.** Al ser vectorial no pierde calidad en ninguna resolución (pantallas retina, 4K) y pesa muy pocos kilobytes. |
|                | `.jpg`, `.jpeg` | Raster (Con pérdidas)       | No              | Fotografías complejas y escenas con miles de colores y degradados suaves.                                                                                   |
|                | `.png`          | Raster (Sin pérdidas)       | Sí (Canal alfa) | Imágenes con transparencias complejas, capturas de pantalla o gráficos que contengan tipografía nítida.                                                     |
|                | `.gif`          | Raster (256 colores)        | 1 color binario | Animaciones sencillas tradicionales. Hoy reemplazado por WebP animado o vídeo MP4/WebM por su ineficiente compresión.                                       |
|                | `.avif`         | Raster (Basado en AV1)      | Sí              | Compresión de última generación, superior a WebP para sitios de alto tráfico con fotos HD.                                                                  |

#### 4. Rendimiento y Core Web Vitals: Evitar el salto de contenido (CLS)

##### ¿Por qué indicar siempre `width` y `height`?

Antiguamente, muchas personas utilizaban `width` y `height` de forma errónea para encoger fotografías gigantescas en pantalla (deformando la imagen o malgastando datos móviles).

En el desarrollo web moderno, declarar **los atributos `width` y `height` con el tamaño original o relación de aspecto de la imagen** permite que el navegador calcule el espacio necesario *antes* de que el archivo termine de descargarse.

> [!NOTE]
> **Adiós al Cumulative Layout Shift (CLS)**
>
> Sin las dimensiones declaradas, el texto de la página se coloca arriba y luego pega un "salto brusco" hacia abajo cuando la imagen aparece de golpe, estropeando la experiencia del usuario.

##### Práctica recomendada (HTML + CSS)

``` html
<!-- HTML: dimensiones intrínsecas -->
<img src="paisaje.webp" 
     alt="Atardecer en la playa"
     width="1200" 
     height="800"
     loading="lazy"
     class="img-fluid">
```

En {{< g "css" "CSS" >}} responsivo (o con la clase `.img-fluid` de {{< g "bootstrap" "Bootstrap" >}}), la imagen se adaptará al ancho del contenedor mediante `max-width: 100%; height: auto;` sin deformarse.

##### Carga diferida con `loading="lazy"`

El atributo `loading="lazy"` indica al navegador que no descargue la imagen de inmediato si se encuentra fuera de la pantalla inicial (*below the fold*). Se descargará únicamente cuando el usuario se desplace hacia ella.

**Excepción:** No utilices `loading="lazy"` en la imagen principal o cabecera que el usuario ve nada más abrir la página (*hero image* o LCP), ya que en ese caso retrasaría innecesariamente la primera pintura de la web.

#### 5. Imágenes como hipervínculos

Para convertir una imagen en un enlace interactivo, se introduce la etiqueta `<img>` dentro de las etiquetas `<a>` y `</a>`:

``` html
<a href="https://www.iessanvicente.com" target="_blank" rel="noopener noreferrer">
    <img src="imagenes/logo_instituto.png" 
         alt="Ir al portal del IES San Vicente" 
         width="200" 
         height="60">
</a>
```

> [!NOTE]
> **Accesibilidad en imágenes-enlace**
>
> Dado que el enlace no tiene texto visible, el contenido del atributo `alt` de la imagen se convierte en el *nombre accesible* del enlace. Debe describir la acción o destino (p. ej. *"Ir al portal del IES San Vicente"* en lugar de simplemente *"logotipo"*).

##### Ejercicio 5: Inserción de imágenes

Inserción de imágenes con diferentes rutas, formatos y dimensiones en un documento HTML.

[Ver enunciado del Ejercicio 5](/ud02-html/ud02-practicas/)

##### Ejercicio 6: Imágenes con enlace

Transformación de imágenes en {{< g "hipervinculo" "hipervínculos" >}} que redirigen a sitios externos.

[Ver enunciado del Ejercicio 6](/ud02-html/ud02-practicas/)

#### 6. Semántica HTML5: \<figure\> y \<figcaption\>

Tradicionalmente, para poner un pie de foto a una imagen se recurría a tablas o divisiones con clases manuales. {{< g "html5" "HTML5" >}} introdujo dos elementos semánticos dedicados:

- `<figure>`: Representa contenido autocontenido (fotos, esquemas, fragmentos de código, citas) que se referencia desde el flujo principal del documento.
- `<figcaption>`: Define la leyenda, título o pie explicativo de la figura (debe ser el primer o último hijo dentro de `<figure>`).

``` html
<figure class="text-center">
    <img src="../imagenes/logo.jpg" 
         alt="Logotipo de LMSGI" 
         width="120" 
         height="120" 
         class="rounded-circle shadow-sm">
    <figcaption class="text-secondary small mt-2">
        Figura 1. Emblema del módulo formativo LMSGI.
    </figcaption>
</figure>
```

<figure>
<img src="../../imagenes/logo.jpg" width="100" height="100" alt="Logotipo de LMSGI" />
<figcaption><em>Figura 1. Emblema del módulo formativo LMSGI.</em></figcaption>
</figure>

#### 7. Imágenes adaptativas con \<picture\>

El elemento `<picture>` contiene una o varias etiquetas `<source>` y una etiqueta `<img>` final de respaldo (*fallback*). Permite al navegador elegir de forma inteligente qué imagen descargar según dos criterios:

1.  **Soporte de formatos modernos:** Enviar WebP o AVIF a navegadores compatibles, y JPG antiguo como respaldo si no lo son.
2.  **Dirección de arte (Media Queries):** Mostrar una imagen recortada en vertical para móviles y una panorámica en pantallas de escritorio.

``` html
<picture>
    <!-- Si el navegador soporta AVIF, descarga este formato ultra-optimizado -->
    <source srcset="banner.avif" type="image/avif">
    
    <!-- Si soporta WebP, lo descarga como segunda preferencia -->
    <source srcset="banner.webp" type="image/webp">
    
    <!-- Respaldo universal obligatorio para cualquier navegador antiguo -->
    <img src="banner.jpg" alt="Promoción del curso LMSGI" width="1200" height="400">
</picture>
```

#### 8. Mapas de imágenes (\<map\> y \<area\>)

Un **mapa de imágenes** permite definir diferentes zonas geométricas activas (zonas calientes o *hotspots*) sobre una misma imagen, de modo que hacer clic en cada área redirija a una URL distinta.

##### Elementos y atributos que componen el mapa:

- `<img usemap="#nombre_mapa">`: La imagen vincula el mapa mediante el atributo `usemap`, que debe comenzar con la almohadilla `#` y coincidir con el nombre del mapa.
- `<map name="nombre_mapa">`: Contenedor de las regiones interactivas.
- `<area>`: Elemento vacío que define cada zona geométrica. Sus atributos esenciales son:
  - `shape`: Forma geométrica de la región:
    - `rect`: Rectángulo definido por las coordenadas de su esquina superior izquierda y su esquina inferior derecha: `coords="x1,y1,x2,y2"`.
    - `circle`: Círculo definido por las coordenadas del centro y su radio: `coords="x_centro,y_centro,radio"`.
    - `poly`: Polígono irregular formado por una serie de pares de coordenadas consecutivas (x,y) de cada vértice: `coords="x1,y1,x2,y2,x3,y3,..."`.
    - `default`: Define toda la región restante de la imagen que no esté cubierta por otras áreas.
  - `coords`: Coordenadas en píxeles medidas desde el vértice superior izquierdo de la imagen (origen 0,0).
  - `href`: Dirección URL a la que conduce el clic en esa región.
  - `alt`: **Obligatorio** por accesibilidad para que los lectores de pantalla puedan anunciar a dónde lleva cada zona del mapa.
  - `title`: Texto informativo emergente que aparece al situar el ratón encima del área.

##### Ejemplo completo de mapa de imagen rectangular:

``` html
<!-- 1. Imagen que activa el mapa mediante usemap -->
<img src="../imagenes/Ej6_2_colores.jpg" usemap="#mapacolores" alt="Panel de 4 colores interactivo" width="400" height="400">

<!-- 2. Definición del mapa con el atributo name correspondiente -->
<map name="mapacolores">
    <area shape="rect" coords="0,0,190,190" href="amarillo.html" alt="Región Amarilla" title="Región Amarilla">
    <area shape="rect" coords="210,0,400,190" href="verde.html" alt="Región Verde" title="Región Verde">
    <area shape="rect" coords="0,210,190,400" href="azul.html" alt="Región Azul" title="Región Azul">
    <area shape="rect" coords="210,210,400,400" href="rojo.html" alt="Región Roja" title="Región Roja">
</map>
```

> [!WARNING]
> **Consideración profesional contemporánea**
>
> Los mapas de imágenes tradicionales con `<map>` y coordenadas fijas en píxeles fueron concebidos para pantallas de escritorio estáticas. En el diseño web {{< g "responsive" "responsive" >}} moderno, al encogerse una imagen para adaptarse a una pantalla móvil, las coordenadas fijas dejan de encajar con el gráfico. Por ello, en proyectos actuales se suelen utilizar **gráficos vectoriales interactivos SVG** o capas CSS posicionadas en porcentaje.

##### Ejercicio 6_2

Creación de un mapa con 4 regiones rectangulares vinculadas a diferentes archivos HTML.

[Ver Ejercicio 6_2](/ud02-html/ud02-practicas/)

##### Ejercicio 6_3

Incorporación de cuadros de ayuda emergentes con el atributo `title` en cada región.

[Ver Ejercicio 6_3](/ud02-html/ud02-practicas/)

##### Ejercicio 6_4

Definición de regiones irregulares complejas utilizando formas poligonales (`poly`).

[Ver Ejercicio 6_4](/ud02-html/ud02-practicas/)

## 7. Listas en HTML5 {#t-07}

### 07. Listas en HTML5

Listas no ordenadas (`<ul>`), listas ordenadas (`<ol>`) con atributos modernos (`start`, `reversed`, `type`), listas anidadas y listas de descripción (`<dl>`).

Las listas son elementos estructurales fundamentales en HTML. Permiten agrupar conjuntos de elementos relacionados, garantizando que lectores de pantalla y motores de búsqueda comprendan la relación jerárquica de la información.

#### 1. Listas no ordenadas (\<ul\>)

Una lista no ordenada (*unordered list*) se utiliza cuando el **orden de los elementos no altera su significado** (p. ej. ingredientes para cocinar, características de un producto o enlaces de navegación).

Se define con la {{< g "etiqueta" "etiqueta" >}} contenedora `<ul>` y cada elemento individual se crea con `<li>` (*list item*). Los navegadores renderizan por defecto cada elemento precedido por un punto o viñeta.

##### Código HTML:

``` html
<ul>
    <li>HTML5 (Lenguaje de Marcas)</li>
    <li>CSS3 (Hojas de Estilo)</li>
    <li>JavaScript (Interactividad)</li>
</ul>
```

##### Resultado en el navegador:

- {{< g "html5" "HTML5" >}} (Lenguaje de Marcas)
- CSS3 (Hojas de Estilo)
- {{< g "javascript" "JavaScript" >}} (Interactividad)

> [!NOTE]
> **Listas en Menús de Navegación**
>
> La inmensa mayoría de barras de navegación en la web (incluidas las de {{< g "bootstrap" "Bootstrap" >}} y los menús accesibles para lectores de pantalla) se construyen internamente como una lista `<ul>` dentro de un contenedor `<nav>`. Los estilos visuales (ocultar viñetas, colocar en horizontal o añadir espaciado) se aplican mediante {{< g "css" "CSS" >}} con `list-style: none` y `display: flex`.

##### Atributos obsoletos en \<ul\> (HTML5):

Antiguamente en HTML 4 se usaban `type="disc|circle|square"` y `compact`. En HTML5 ambos son **obsoletos**. Para personalizar o eliminar las viñetas, se debe emplear siempre la propiedad CSS `list-style-type`.

##### Ejercicio 7: Listas básicas

Maquetación de páginas organizando contenidos mediante listas no ordenadas y ordenadas.

[Ver Ejercicio 7](/ud02-html/ud02-practicas/)

##### Ejercicio 8: Listas con hipervínculos

Transformación de cada elemento de la lista en un enlace web a sitios externos.

[Ver Ejercicio 8](/ud02-html/ud02-practicas/)

#### 2. Listas ordenadas (\<ol\>) y sus atributos en HTML5

Una lista ordenada (*ordered list*) se emplea cuando el **orden de los elementos es estrictamente relevante**: pasos de una receta, procedimientos de instalación, clasificaciones o algoritmos paso a paso.

##### Atributos nativos y estándares de \<ol\> en HTML5:

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Atributo</th>
<th>Valores permitidos</th>
<th>Significado y Utilidad en HTML5</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>type</code></td>
<td><code>1</code> (Decimal: 1, 2, 3...)<br />
<code>a</code> (Minúsculas: a, b, c...)<br />
<code>A</code> (Mayúsculas: A, B, C...)<br />
<code>i</code> (Romanos minúsculas: i, ii, iii...)<br />
<code>I</code> (Romanos mayúsculas: I, II, III...)</td>
<td>Establece el sistema de numeración. Es plenamente estándar en HTML5 cuando el tipo de ordenación aporta significado legal o jerárquico al documento.</td>
</tr>
<tr class="even">
<td><code>start</code></td>
<td>Número entero (p. ej. <code>start="5"</code>)</td>
<td><strong>Estándar en HTML5.</strong> Define el valor numérico inicial de la lista. Resulta imprescindible cuando una lista numerada se interrumpe con texto explicativo y continúa más abajo.</td>
</tr>
<tr class="odd">
<td><code>reversed</code></td>
<td>Atributo booleano (presente o ausente)</td>
<td>. Invierte la numeración en sentido descendente (p. ej. 3, 2, 1). Ideal para cuentas atrás o listas "Top 10".</td>
</tr>
<tr class="even">
<td><code>value</code> (en <code>&lt;li&gt;</code>)</td>
<td>Número entero (p. ej. <code>&lt;li value="10"&gt;</code>)</td>
<td>Modifica de forma puntual el ordinal de un elemento concreto dentro de una lista ordenada, continuando la numeración sucesiva a partir de dicho valor.</td>
</tr>
</tbody>
</table>

##### Código con `start` y `type`:

``` html
<!-- Empieza en la letra D (4) con mayúsculas -->
<ol type="A" start="4">
    <li>Fase de Análisis</li>
    <li>Fase de Diseño</li>
    <li>Fase de Implementación</li>
</ol>
```

##### Resultado en el navegador:

4.  Fase de Análisis
5.  Fase de Diseño
6.  Fase de Implementación

##### Código con `reversed` (cuenta atrás):

``` html
<!-- Cuenta atrás automática en HTML5 -->
<ol reversed>
    <li>Lanzamiento del cohete</li>
    <li>Comprobación final de sistemas</li>
    <li>Encendido de motores principales</li>
</ol>
```

##### Resultado en el navegador:

1.  Lanzamiento del cohete
2.  Comprobación final de sistemas
3.  Encendido de motores principales

#### 3. Listas anidadas (Jerarquías multinivel)

Para crear una sublista o lista jerárquica de varios niveles, es obligatorio seguir una **regla sintáctica estricta**:

> [!WARNING]
> **Regla de oro**
>
> Una sublista (sea `<ul>` o `<ol>`) debe anidarse siempre **DENTRO de una etiqueta `<li>` padre**, antes de su etiqueta de cierre `</li>`. Colocar una sublista directamente entre dos `<li>` o como hija directa de otra lista es un error de validación HTML.

##### Estructura correcta:

``` html
<ul>
    <li>Módulo de Desarrollo Web
        <!-- Sublista DENTRO del <li> -->
        <ul>
            <li>HTML5 Semántico</li>
            <li>CSS3 y Bootstrap 5</li>
            <li>JavaScript ES6+</li>
        </ul>
    </li>
    <li>Módulo de Bases de Datos</li>
</ul>
```

##### Resultado en el navegador:

- Módulo de Desarrollo Web
  - HTML5 Semántico
  - CSS3 y Bootstrap 5
  - JavaScript ES6+
- Módulo de Bases de Datos

##### Ejercicio 9: Listas anidadas complejas

Construcción de un índice temático jerárquico anidando listas de varios niveles con numeraciones combinadas.

[Ver Ejercicio 9](/ud02-html/ud02-practicas/)

#### 4. Listas de descripción (\<dl\>, \<dt\>, \<dd\>)

Conocidas en HTML 4 como "listas de definición", en HTML5 se denominan formalmente **listas de descripción** (*description list*). Se componen de:

- `<dl>`: Elemento contenedor que agrupa los pares de términos y descripciones.
- `<dt>` (*description term*): Término, nombre, concepto o clave.
- `<dd>` (*description details*): Valor, definición, explicación o detalle asociado al término precedente.

##### Casos de uso habituales:

**Glosarios de términos** Palabras técnicas seguidas de su definición académica. **Fichas técnicas** Asociaciones clave-valor como especificaciones de ordenadores (Procesador, RAM, GPU). **Preguntas frecuentes (FAQ)** Donde `<dt>` representa la pregunta y `<dd>` la respuesta.

##### Código HTML:

``` html
<dl>
    <dt class="fw-bold text-primary">HTML5</dt>
    <dd>Lenguaje de marcas estándar para estructurar páginas web.</dd>
    
    <dt class="fw-bold text-primary">CSS3</dt>
    <dd>Lenguaje de hojas de estilo utilizado para el diseño y presentación visual.</dd>
    
    <dt class="fw-bold text-primary">Bootstrap 5</dt>
    <dd>Framework CSS responsivo basado en clases de utilidad y componentes modernos.</dd>
</dl>
```

##### Resultado en el navegador:

HTML5  
Lenguaje de marcas estándar para estructurar páginas web.

CSS3  
Lenguaje de hojas de estilo utilizado para el diseño y presentación visual.

Bootstrap 5  
Framework CSS responsivo basado en clases de utilidad y componentes modernos.

##### Agrupación semántica con \<div\> en HTML5:

Una importante novedad de la especificación moderna es que **está permitido envolver cada par `<dt>` / `<dd>` dentro de una etiqueta `<div>` directa** dentro del `<dl>`. Esto facilita enormemente la maquetación en dos columnas o cuadrículas mediante CSS Flexbox o Grid sin romper la validez del documento.

##### Ejercicio 10: Listas de descripción

Creación de un catálogo o glosario de términos con sangrías y pares de conceptos bien estructurados.

[Ver Ejercicio 10](/ud02-html/ud02-practicas/)

## 8. Tablas en HTML5 {#t-08}

### 08. Tablas en HTML5

Estructura semántica con `<table>`, `<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, encabezados accesibles con `scope`, combinación de celdas (`colspan` y `rowspan`) y diseño responsivo.

> [!WARNING]
> **Regla de Oro: Las tablas son SOLO para Datos Tabulares**
>
> En los primeros años de la web (HTML 3.2 y HTML 4), se abusaba de tablas invisibles para colocar columnas, menús y maquetar la interfaz gráfica de los sitios web. **En el desarrollo web moderno, esto es una mala práctica severa.** La maquetación estructural debe realizarse exclusivamente con {{< g "css" "CSS" >}} (Grid y Flexbox). El elemento `<table>` debe reservarse únicamente para información estructurada en filas y columnas bidimensionales (horarios, calendarios, tablas de precios, estadísticas, inventarios).

#### 1. Estructura básica: \<table\>, \<tr\>, \<td\> y \<caption\>

Una tabla HTML se organiza de forma bidimensional fila por fila mediante los siguientes elementos estructurales:

- `<table>`: Elemento raíz contenedor que engloba toda la tabla.
- `<caption>`: **Título accesible de la tabla.** Debe ser obligatoriamente el *primer hijo inmediato* dentro de `<table>`. Describe brevemente el contenido de la tabla a lectores de pantalla y usuarios visuales.
- `<tr>` (*table row*): Representa cada fila horizontal de la tabla.
- `<td>` (*table data*): Representa cada celda individual que contiene un dato.

##### Código HTML estándar:

``` html
<table class="table table-bordered table-striped">
    <caption>Horario lectivo matinal - 1º DAW</caption>
    <tr>
        <td>Lunes</td>
        <td>Martes</td>
        <td>Miércoles</td>
    </tr>
    <tr>
        <td>LMSGI</td>
        <td>Bases Datos</td>
        <td>Programación</td>
    </tr>
</table>
```

##### Previsualización en el navegador:

|       |             |              |
|-------|-------------|--------------|
| Lunes | Martes      | Miércoles    |
| LMSGI | Bases Datos | Programación |

Horario lectivo matinal - 1º DAW

##### Atributos visuales obsoletos en HTML5:

Atributos como `border="..."`, `cellspacing="..."`, `cellpadding="..."`, `width="..."`, `height="..."`, `align="..."`, `valign="..."` y `bgcolor="..."` están **totalmente obsoletos** en la especificación {{< g "html5" "HTML5" >}}. Todos los márgenes, rellenos, alineaciones y colores deben aplicarse mediante CSS nativo o con las clases de utilidad de {{< g "bootstrap" "Bootstrap" >}} 5 (como `.table`, `.table-hover`, `.text-center`, `.align-middle`).

##### Ejercicio 11: Horario de clase con tabla básica

Creación de una página web con una tabla que represente el horario semanal del ciclo formativo (10 filas y 6 columnas).

[Ver Ejercicio 11](/ud02-html/ud02-practicas/)

#### 2. Celdas de cabecera (\<th\>) y el atributo scope

Las celdas que contienen títulos o encabezados descriptivos no deben ser `<td>`, sino **`<th>`** (*table header*). Por defecto, los navegadores las muestran en negrita y centradas, pero su verdadero valor es **semántico y de accesibilidad**.

##### El atributo `scope` (Accesibilidad WCAG):

Para que los programas lectores de pantalla para personas invidentes sepan a qué datos corresponde cada cabecera mientras navegan celda por celda, debemos indicar la dirección con el atributo `scope`:

| Valor de `scope` | Significado y Comportamiento                                                                    |
|------------------|-------------------------------------------------------------------------------------------------|
| `scope="col"`    | Indica que el `<th>` es la cabecera de todas las celdas de la **columna** situada debajo de él. |
| `scope="row"`    | Indica que el `<th>` es la cabecera de todas las celdas de la **fila** situada a su derecha.    |

##### Ejemplo accesible con `scope`:

``` html
<table class="table table-bordered">
    <caption>Lenguajes de programación web</caption>
    <tr>
        <th scope="col">Código</th>
        <th scope="col">Acrónimo</th>
        <th scope="col">Nombre Completo</th>
    </tr>
    <tr>
        <th scope="row">01</th>
        <td>HTML</td>
        <td>HyperText Markup Language</td>
    </tr>
    <tr>
        <th scope="row">02</th>
        <td>CSS</td>
        <td>Cascading Style Sheets</td>
    </tr>
</table>
```

##### Previsualización:

| Código | Acrónimo | Nombre Completo           |
|--------|----------|---------------------------|
| 01     | HTML     | HyperText Markup Language |
| 02     | CSS      | Cascading Style Sheets    |

Lenguajes de programación web

##### Ejercicio 12: Celdas destacadas y encabezados

Modificación del horario escolar introduciendo celdas de cabecera semánticas en días y franjas horarias.

[Ver Ejercicio 12](/ud02-html/ud02-practicas/)

#### 3. Grupos semánticos: \<thead\>, \<tbody\> y \<tfoot\>

Las tablas complejas deben dividirse en secciones semánticas claramente diferenciadas:

- `<thead>` (Cabecera): Agrupa las filas con los títulos de las columnas. Si una tabla larga se imprime en varias páginas, el navegador repetirá automáticamente el `thead` al inicio de cada hoja.
- `<tbody>` (Cuerpo de datos): Contiene las filas con los registros de datos principales. Una tabla puede tener varios `<tbody>` consecutivos si se desea dividir el contenido en diferentes bloques temáticos.
- `<tfoot>` (Pie de tabla): Contiene filas de resumen, totales, promedios o notas al pie de la tabla.

##### Ejemplo completo de factura con \<thead\>, \<tbody\> y \<tfoot\>:

``` html
<table class="table table-bordered table-hover">
    <caption>Detalle del pedido #4892</caption>
    <thead class="table-dark">
        <tr>
            <th scope="col">Artículo</th>
            <th scope="col">Cantidad</th>
            <th scope="col">Precio Unitario</th>
            <th scope="col">Subtotal</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Teclado Mecánico RGB</td>
            <td>2</td>
            <td>45.00 €</td>
            <td>90.00 €</td>
        </tr>
        <tr>
            <td>Ratón Óptico Ergonómico</td>
            <td>1</td>
            <td>25.00 €</td>
            <td>25.00 €</td>
        </tr>
    </tbody>
    <tfoot class="table-secondary fw-bold">
        <tr>
            <td colspan="3" class="text-end">Total a pagar:</td>
            <td>115.00 €</td>
        </tr>
    </tfoot>
</table>
```

![Estructura de thead, tbody y tfoot en tablas HTML](https://lorenalresusta.github.io/LM/html/imagenes/tablas.png)

Figura 1. Esquema organizativo de filas agrupadas por cabecera, cuerpo y pie.

##### Ejercicio 14: Cabecera, cuerpos y pie de tabla

Maquetación de tablas organizadas en múltiples bloques de datos utilizando `thead`, `tbody` y `tfoot`.

[Ver Ejercicio 14](/ud02-html/ud02-practicas/)

#### 4. Grupos de columnas (\<colgroup\> y \<col\>)

Las {{< g "etiqueta" "etiquetas" >}} `<colgroup>` y `<col>` permiten aplicar propiedades y estilos (como anchura en porcentaje o color de fondo) a **columnas enteras** de una sola vez, sin necesidad de repetir clases o estilos celda por celda en cada `<td>`.

Deben ubicarse siempre **al principio de la tabla**, justo después de `<caption>` y antes de `<thead>` o `<tr>`.

``` html
<table class="table">
    <caption>Listado de calificaciones con colgroup</caption>
    <colgroup>
        <!-- Columna 1 (Nombres): 40% del ancho total -->
        <col style="width: 40%;">
        <!-- Columnas 2 y 3 (Notas): 30% del ancho cada una con fondo suave -->
        <col span="2" style="width: 30%; background-color: #f8f9fa;">
    </colgroup>
    <thead>
        <tr>
            <th>Estudiante</th>
            <th>Evaluación 1</th>
            <th>Evaluación 2</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Laura Martínez</td>
            <td>8.5</td>
            <td>9.0</td>
        </tr>
    </tbody>
</table>
```

##### Ejercicio 13: Anchos de columna con colgroup

Definición de anchos proporcionales para la primera columna y las sucesivas mediante `<colgroup>`.

[Ver Ejercicio 13](/ud02-html/ud02-practicas/)

#### 5. Fusión de celdas: colspan y rowspan

Para combinar celdas contiguas se utilizan los atributos **`colspan`** y **`rowspan`** dentro de una etiqueta `<td>` o `<th>`:

`colspan="n"` (Combinar Columnas)

Hace que una celda se expanda **horizontalmente** abarcando *n* columnas contiguas a su derecha.

> [!WARNING]
> **¡Importante!**
>
> Las celdas absorbidas por la fusión deben **eliminarse del código HTML** de esa misma fila para que no se descuadre la tabla.

`rowspan="n"` (Combinar Filas)

Hace que una celda se expanda **verticalmente** abarcando *n* filas contiguas hacia abajo.

> [!WARNING]
> **¡Importante!**
>
> En las filas siguientes situadas debajo, debes **omitir la celda** ocupada por el `rowspan` para evitar desbordar el número de columnas.

##### Código con celdas combinadas:

``` html
<table class="table table-bordered table-demo">
    <caption>Ejemplo de combinación</caption>
    <tr>
        <!-- Esta celda ocupa 2 columnas -->
        <th colspan="2" class="table-primary">Cabecera 1 y 2 (colspan=2)</th>
        <th>Cabecera 3</th>
    </tr>
    <tr>
        <!-- Esta celda ocupa 2 filas -->
        <td rowspan="2" class="table-success">Fila 1 y 2 (rowspan=2)</td>
        <td>Dato A</td>
        <td>Dato B</td>
    </tr>
    <tr>
        <!-- La primera celda ya está ocupada por el rowspan anterior -->
        <td>Dato C</td>
        <td>Dato D</td>
    </tr>
</table>
```

##### Previsualización del resultado:

<table>
<caption>Ejemplo de combinación</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th colspan="2">Cabecera 1 y 2 (colspan=2)</th>
<th>Cabecera 3</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td rowspan="2">Fila 1 y 2<br />
(rowspan=2)</td>
<td>Dato A</td>
<td>Dato B</td>
</tr>
<tr class="even">
<td>Dato C</td>
<td>Dato D</td>
</tr>
</tbody>
</table>

Ejemplo de combinación

##### Ejercicio 15

Combinación de columnas horizontales con `colspan`.

[Ver Ej. 15](/ud02-html/ud02-practicas/)

##### Ejercicio 16

Combinación de filas verticales con `rowspan`.

[Ver Ej. 16](/ud02-html/ud02-practicas/)

##### Ejercicio 17

Tabla compleja combinando simultáneamente filas y columnas.

[Ver Ej. 17](/ud02-html/ud02-practicas/)

##### Ejercicio 18

Reto final de maquetación avanzada de datos tabulares.

[Ver Ej. 18](/ud02-html/ud02-practicas/)

#### 6. Tablas responsivas en dispositivos móviles

Uno de los desafíos clásicos de las tablas es que no se pueden encoger indefinidamente en una pantalla estrecha de teléfono móvil sin solapar el texto de sus celdas.

La solución estándar de la industria consiste en envolver el elemento `<table>` dentro de un contenedor con la clase **`.table-responsive`** de Bootstrap 5 (o aplicando `overflow-x: auto;` en CSS):

``` html
<!-- Contenedor que activa el desplazamiento horizontal suave en móviles -->
<div class="table-responsive">
    <table class="table table-bordered table-striped">
        ...
    </table>
</div>
```

De esta forma, en pantallas grandes la tabla se ve completa y expandida, mientras que en smartphones el usuario puede desplazar la tabla lateralmente con el dedo de forma fluida, sin deformar ni romper el resto de la página web.

## 9. Marcos en la Web (`<iframe>`) {#t-09}

### 09. Marcos en la Web: El elemento \<iframe\>

Incrustación de contextos de navegación independientes con `<iframe>`, erradicación de `<frameset>`, accesibilidad con `title`, aislamiento seguro con `sandbox` y diseño {{< g "responsive" "adaptativo" >}} con {{< g "bootstrap" "Bootstrap" >}}.

#### 1. Evolución histórica: La desaparición de \<frameset\>

En las décadas de 1990 y principios de 2000 (HTML 4.01), existían dos formas de trabajar con marcos:

1.  **Conjuntos de marcos (`<frameset>`, `<frame>`, `<noframes>`):** Dividían la ventana completa del navegador en paneles estáticos independientes sustituyendo al elemento `<body>`.
2.  **Marcos en línea (`<iframe>` - *inline frames*):** Permiten incrustar un documento web secundario dentro del flujo normal de una página con su propio `<body>`.

> [!WARNING]
> **Erradicación total de \<frameset\> en {{< g "html5" "HTML5" >}}**
>
> La especificación moderna de HTML5 **eliminó por completo los elementos `<frameset>` y `<frame>`**. Se consideraron una de las peores tecnologías de la historia web debido a que:
>
> - **Rompían el historial del navegador:** El botón "Atrás" dejaba de funcionar de forma lógica.
> - **Impedían guardar en favoritos o compartir URLs:** La barra de direcciones siempre mostraba la página marco raíz, ocultando la URL del contenido real.
> - **Destruían el SEO:** Los motores de búsqueda indexaban páginas sueltas sin su menú de navegación.
> - **Graves problemas de accesibilidad:** Para lectores de pantalla suponía una navegación caótica e incomprensible.

En la web moderna, **el único estándar admitido es el marco en línea: `<iframe>`**.

#### 2. Sintaxis básica y atributos esenciales de \<iframe\>

Un `<iframe>` crea un **contexto de navegación anidado** (*nested browsing context*). Es decir, renderiza un documento HTML completo independiente dentro del documento padre.

##### Sintaxis moderna recomendada en HTML5:

``` html
<iframe src="https://www.openstreetmap.org/export/embed.html?..." 
        title="Ubicación geográfica del centro educativo" 
        width="600" 
        height="400" 
        loading="lazy">
</iframe>
```

| Atributo                                                  | Valor / Tipo            | Propósito y Buenas Prácticas Modernas                                                                                                                                             |
|-----------------------------------------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `src`                                                     | URL relativa o absoluta | Ruta o dirección web de la página o recurso externo que se desea incrustar.                                                                                                       |
| `title`                                                   | Texto descriptivo       | **Obligatorio para accesibilidad (WCAG).** Describe el contenido del marco para que los usuarios con lectores de pantalla sepan qué contiene sin necesidad de interactuar con él. |
| `width` / `height`                                        | Entero en píxeles       | Dimensiones fijas del marco. En HTML5 **no llevan 'px' ni '%'**; el diseño adaptable se controla con CSS.                                                                         |
| `loading`                                                 | `lazy` \| `eager`       | Optimización de rendimiento (Core Web Vitals). `loading="lazy"` pospone la carga de mapas o vídeos pesados hasta que el usuario hace scroll hacia ellos.                          |
| `name`                                                    | Identificador de texto  | Asigna un nombre al marco para actuar como destino de enlaces con el atributo `target` (p. ej. `<a target="mi_marco">`).                                                          |
| `frameborder`, `scrolling`, `marginwidth`, `marginheight` | Valores obsoletos       | . Para quitar bordes o ajustar barras de scroll se debe utilizar CSS con `border: 0;` o `overflow: hidden;`.                                                                      |

#### 3. Ciberseguridad web: El atributo `sandbox`

Incrustar páginas de sitios web de terceros en tu propia web entraña importantes riesgos de seguridad (robo de cookies, ejecución de scripts maliciosos XSS, apertura de ventanas emergentes o redirección de tu sitio a una web fraudulenta).

Para solucionar esto, HTML5 introdujo el atributo **`sandbox`**, que crea una caja de arena de seguridad de máximo aislamiento.

Modo Restrictivo Máximo: `<iframe sandbox>`

Si se añade `sandbox` sin ningún valor adicional, **se bloquea absolutamente todo**:

- Desactiva la ejecución de {{< g "javascript" "JavaScript" >}}.
- Impide enviar {{< g "formulario" "formularios" >}}.
- Bloquea pop-ups o nuevas pestañas.
- Impide el acceso a cookies, LocalStorage o SessionStorage del navegador.
- Impide que el {{< g "iframe" "iframe" >}} redireccione la página principal.

Permisos Selectivos Controlados

Podemos otorgar permisos específicos separándolos por espacios:

- `allow-scripts`: Permite ejecutar JavaScript dentro del marco.
- `allow-same-origin`: Permite al contenido mantener su origen original.
- `allow-forms`: Permite enviar formularios dentro del marco.
- `allow-popups`: Permite abrir enlaces con `target="_blank"`.
- `allow-modals`: Permite abrir diálogos modales (como `window.alert`).

##### Ejemplo de incrustación segura:

``` html
<!-- Permite scripts y formularios pero bloquea acceso a almacenamiento y redirecciones -->
<iframe src="https://widget-externo.com/formulario" 
        title="Formulario de encuesta externa"
        sandbox="allow-scripts allow-forms">
</iframe>
```

#### 4. Casos de uso contemporáneos de \<iframe\>

##### A. Incrustación de vídeos de plataformas (YouTube / Vimeo)

Para reproducir un vídeo de YouTube se utiliza la URL en formato `embed` junto con la política de permisos `allow` y `allowfullscreen`:

``` html
<iframe width="560" 
        height="315" 
        src="https://www.youtube.com/embed/dTA9Yd0ODiE" 
        title="Tutorial de LMSGI en YouTube" 
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
        allowfullscreen>
</iframe>
```

##### B. Incrustación de mapas interactivos (OpenStreetMap / Google Maps)

Permite añadir un mapa navegable y táctil en páginas de contacto sin necesidad de programación JavaScript compleja:

``` html
<iframe width="100%" 
        height="300" 
        src="https://www.openstreetmap.org/export/embed.html?bbox=-0.525%2C38.395%2C-0.515%2C38.405&layer=mapnik" 
        title="Ubicación en OpenStreetMap"
        loading="lazy">
</iframe>
```

##### C. Enlaces que cargan contenido dentro de un \<iframe\>

Mediante el atributo `name` del iframe y el atributo `target` de una {{< g "etiqueta" "etiqueta" >}} `<a>`, podemos hacer que al hacer clic en un enlace su destino se abra dentro del marco sin recargar la página entera:

##### Código del visor con target:

``` html
<!-- Enlaces con target dirigido al nombre del marco -->
<div class="btn-group mb-3">
    <a href="./10_capas.html" target="visor_temario" class="btn btn-sm btn-outline-primary">
        Ver Lección 10 (Capas)
    </a>
    <a href="./11_formularios.html" target="visor_temario" class="btn btn-sm btn-outline-primary">
        Ver Lección 11 (Formularios)
    </a>
</div>

<!-- Marco receptor con el atributo name correspondiente -->
<iframe name="visor_temario" 
        src="./10_capas.html" 
        title="Visor interactivo de temas" 
        width="100%" 
        height="280" 
        class="border rounded shadow-sm">
</iframe>
```

#### 5. Marcos adaptativos para móviles (Bootstrap 5 Ratio)

Uno de los fallos más habituales al insertar vídeos o mapas con `<iframe>` es definir un ancho fijo como `width="560"`. En teléfonos móviles con pantallas de 360px a 400px de ancho, el marco desborda la pantalla horizontalmente.

La solución moderna en **Bootstrap 5** es envolver el `<iframe>` en un contenedor con la clase **`.ratio`** y la proporción deseada (p. ej. `.ratio-16x9`, `.ratio-4x3` o `.ratio-21x9`):

``` html
<!-- Contenedor responsivo 16:9 automático -->
<div class="ratio ratio-16x9 rounded-4 shadow-sm overflow-hidden">
    <iframe src="https://www.youtube.com/embed/dTA9Yd0ODiE" 
            title="Vídeo demostrativo del temario" 
            allowfullscreen>
    </iframe>
</div>
```

Gracias a la clase `.ratio`, el reproductor de vídeo o mapa mantendrá siempre su proporción perfecta tanto en un monitor panorámico de sobremesa como en la pantalla vertical de cualquier smartphone.

## 10. Agrupación, Capas y Semántica HTML5 {#t-10}

### 10. Agrupación, Capas y Semántica HTML5

Identificación con `id` y `class`, contenedores genéricos (`<div>` y `<span>`) y la evolución desde las "capas clásicas" hacia las {{< g "etiqueta" "etiquetas" >}} semánticas estructurales de {{< g "html5" "HTML5" >}}.

#### 1. Identificación de elementos: Atributos `id` y `class`

Para que las hojas de estilo ({{< g "css" "CSS" >}}) y los scripts ({{< g "javascript" "JavaScript" >}}) puedan localizar, estilizar o manipular elementos específicos del documento, HTML proporciona dos atributos universales:

El atributo `id` (Identificador Único)

- Asigna un nombre que debe ser **estrictamente único** dentro de todo el documento HTML (no pueden existir dos elementos con el mismo `id`).
- Permite crear destinos de {{< g "hipervinculo" "hipervínculos" >}} ancla (p. ej. `<a href="#contacto">` enlaza con `<section id="contacto">`).
- Es la vía más rápida para seleccionar un elemento en JavaScript: `document.getElementById("miElemento")`.
- Asocia etiquetas con campos en {{< g "formulario" "formularios" >}} mediante `<label for="email">` e `<input id="email">`.

``` html
<!-- id: único e irrepetible -->
<main id="contenido-principal">...</main>
```

El atributo `class` (Clasificador Reutilizable)

- Asigna una categoría o clase que puede ser **compartida por múltiples elementos** del documento.
- Un mismo elemento puede pertenecer a **múltiples clases simultáneamente**, separando sus nombres con un espacio.
- Es la base fundamental del diseño web modular y de frameworks como {{< g "bootstrap" "Bootstrap" >}} (p. ej. `class="btn btn-primary shadow-sm"`).
- En CSS se selecciona con un punto (`.tarjeta`) y en JavaScript con `querySelectorAll(".tarjeta")`.

``` html
<!-- class: reutilizable y combinable -->
<button class="btn btn-primary rounded-pill">Enviar</button>
```

#### 2. Contenedores genéricos: \<div\> y \<span\>

Cuando necesitamos agrupar elementos exclusivamente para aplicarles estilos visuales, crear cuadrículas con CSS (Flexbox o Grid) o manipularlos con JavaScript, pero ningún elemento semántico representa su significado, recurrimos a los **contenedores genéricos neutros**:

| Etiqueta | Tipo de elemento             | Comportamiento y Uso Recomendado                                                                                                                                                                                                                  |
|----------|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `<div>`  | Elemento de bloque (*block*) | Genera un salto de línea antes y después, ocupando por defecto todo el ancho disponible. Sirve para envolver grandes conjuntos de elementos (párrafos, títulos, listas) y crear cajas maquetadas con bordes, rellenos o fondos.                   |
| `<span>` | Elemento en línea (*inline*) | Fluye dentro del texto normal sin provocar saltos de línea, ocupando únicamente el espacio de su contenido. Se emplea para aplicar estilos tipográficos específicos (color, tamaño, negrita) a una palabra o frase concreta dentro de un párrafo. |

##### Ejemplo de código:

``` html
<!-- <div> agrupa un bloque visual completo -->
<div class="p-3 bg-light border rounded">
    <h4>Aviso Importante</h4>
    <p>
        El examen final será el 
        <!-- <span> estiliza un fragmento en línea -->
        <span class="badge bg-danger">25 de junio</span> 
        a primera hora.
    </p>
</div>
```

##### Resultado en el navegador:

#### Aviso Importante

El examen final será el a primera hora.

#### 3. El modelo histórico de "Capas" (HTML 4) y Prácticas del Curso

A mediados de los años 2000, para superar la antigua maquetación con tablas, se popularizó el diseño web basado en **capas**: se dividía la página en bloques `<div>` con identificadores que representaban las partes de la web.

El esquema tradicional enseñado en las prácticas de la asignatura sigue esta estructura:

``` html
<body>
  <!-- Capa contenedora general -->
  <div id="contenedor">
  
    <!-- Capa superior: cabecera y título -->
    <div id="cabecera">
      <h1>Título del Sitio Web</h1>
    </div>
    
    <!-- Capa de navegación: menú e índice -->
    <div id="indice">
      <ul>
        <li><a href="#">Inicio</a></li>
        <li><a href="#">Ejercicios</a></li>
      </ul>
    </div>
    
    <!-- Capa principal: contenido del documento -->
    <div id="cuerpo">
      <p>Contenido principal de la página...</p>
    </div>
    
    <!-- Capa inferior: pie de página -->
    <div id="pie">
      <p>&copy; 2026 - Departamento de Informática</p>
    </div>
    
  </div>
</body>
```

![Esquema clásico de capas con contenedor, cabecera, índice, cuerpo y pie](https://lorenalresusta.github.io/LM/html/imagenes/capas.png)

Figura 1. Esquema estructural del Ejercicio 20 (capas clásicas).

##### Ejercicio 19: Estructuración con capas

Reorganización de los ejercicios del 1 al 10 aplicando las capas `contenedor`, `cabecera`, `indice`, `cuerpo` y `pie`.

[Ver Ejercicio 19](/ud02-html/ud02-practicas/)

##### Ejercicio 20: Esqueleto visual de cajas

Creación de la plantilla base de capas aplicando bordes visuales y márgenes mediante CSS para verificar la estructura.

[Ver Ejercicio 20](/ud02-html/ud02-practicas/)

#### 4. La Revolución Semántica de HTML5: Superando la "Divitis"

> [!NOTE]
> **El problema de la "Divitis" (Div Soup)**
>
> En páginas construidas solo con `<div>`, el navegador, Google y los lectores de pantalla veían un documento plano sin significado. Cada desarrollador nombraba sus capas como quería (`id="cabecera"`, `id="header"`, `id="top"`, `id="banner"`). Para resolver esta anarquía, **HTML5 introdujo etiquetas semánticas con significado estandarizado universal**.

![Mapa estructural de HTML5: header, nav, main, section, article, aside y footer](https://lorenalresusta.github.io/LM/html/imagenes/Layout_HTML5.jpg)

Figura 2. Anatomía semántica de un sitio web moderno en HTML5.

| HTML 4 (Clásico)         | HTML5 (Semántico Estándar) | Significado y Función en la Arquitectura Web                                                                             |
|--------------------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------|
| `<div id="cabecera">`    | `<header>`                 | Cabecera introductoria del sitio o de una sección (contiene logotipo, títulos principales y buscador).                   |
| `<div id="menu">`        | `<nav>`                    | Contenedor de enlaces de navegación principal del sitio web.                                                             |
| `<div id="cuerpo">`      | `<main>`                   | **Contenido principal y único del documento.** Solo puede existir un único `<main>` activo por página.                   |
| `<div class="seccion">`  | `<section>`                | Sección temática genérica dentro de un documento. Casi siempre debe comenzar con un encabezado (`<h2>` o `<h3>`).        |
| `<div class="articulo">` | `<article>`                | Pieza de contenido autocontenida que tiene sentido por sí misma (noticias, entradas de blog, posts, fichas de producto). |
| `<div id="lateral">`     | `<aside>`                  | Contenido tangencial o complementario (barra lateral, enlaces relacionados, publicidad, biografías breves).              |
| `<div id="pie">`         | `<footer>`                 | Pie de página o de una sección (copyright, datos de contacto, enlaces legales y redes sociales).                         |

##### Esqueleto Semántico Moderno en HTML5:

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Portal Web Semántico</title>
</head>
<body>

    <header>
        <h1>Lenguajes de Marcas</h1>
        <nav>
            <ul>
                <li><a href="#">HTML5</a></li>
                <li><a href="#">CSS3</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <article>
            <h2>Introducción al Desarrollo Web Moderno</h2>
            <p>Aprender las bases de la semántica garantiza páginas accesibles y optimizadas.</p>
        </article>
    </main>

    <aside>
        <h3>Recursos Recomendados</h3>
        <p>Enlaces a la documentación oficial de MDN y W3C.</p>
    </aside>

    <footer>
        <p>&copy; 2026 - Departamento de Informática</p>
    </footer>

</body>
</html>
```

## 11. Formularios en HTML5 {#t-11}

{{< ilustra id="ud02-formulario" alt="Un formulario con nombre y edad. Al pulsar Enviar, el navegador junta el atributo name de cada campo con lo que se ha escrito y lo manda al servidor: nombre=Ana y edad=19." pie="Lo que llega al servidor es la pareja name = valor. Sin name, el campo no se envía." >}}

### 11. Formularios Web en HTML5

Estructura de `<form>`, controles interactivos con `<input>`, tipos modernos (`email`, `tel`, `date`, `color`, `number`), validación nativa sin JS, `<label>`, `<datalist>`, `<select>` y `<fieldset>`.

#### 1. Arquitectura de un Formulario Web (\<form\>)

Un {{< g "formulario" "formulario" >}} HTML es una interfaz interactiva que permite al usuario introducir datos para enviarlos a un servidor web (programado en {{< g "php" "PHP" >}}, Node.js, Python o Java) para su almacenamiento, procesamiento o autenticación.

Al enviarse, el navegador empaqueta la información en pares **`nombre=valor`** (asociados al atributo `name` de cada control). Por tanto, **cualquier control que carezca de atributo `name` será ignorado por el navegador al enviar los datos**.

##### Estructura general de la etiqueta \<form\>:

``` html
<form action="procesar.php" method="post" enctype="multipart/form-data">
    <!-- Controles del formulario: etiquetas, campos, botones -->
</form>
```

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th>Atributo</th>
<th>Valores comunes</th>
<th>Propósito y Buenas Prácticas</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>action</code></td>
<td>URL del script o endpoint</td>
<td>Dirección a la que se remitirán los datos (p. ej. <code>registro.php</code> o <code>/api/login</code>). Si se omite, se envía a la misma página actual.</td>
</tr>
<tr class="even">
<td><code>method</code></td>
<td><code>post</code> | <code>get</code></td>
<td><strong><code>post</code>:</strong> Envía los datos ocultos en el cuerpo de la petición HTTP. Obligatorio para contraseñas, datos confidenciales o subida de archivos.<br />
<strong><code>get</code>:</strong> Adjunta los datos visibles en la propia URL (<code>?q=termino&amp;pagina=2</code>). Ideal para búsquedas y filtros consultables.</td>
</tr>
<tr class="odd">
<td><code>enctype</code></td>
<td><code>application/x-www-form-urlencoded</code><br />
<code>multipart/form-data</code></td>
<td>Codificación de envío. Si el formulario incluye campos de subida de archivos (<code>&lt;input type="file"&gt;</code>), es <strong>estrictamente obligatorio</strong> definir <code>enctype="multipart/form-data"</code>.</td>
</tr>
<tr class="even">
<td><code>autocomplete</code></td>
<td><code>on</code> | <code>off</code></td>
<td>Permite o prohíbe que el navegador sugiera valores guardados previamente en el historial del usuario.</td>
</tr>
<tr class="odd">
<td><code>novalidate</code></td>
<td>Atributo booleano</td>
<td>Desactiva la validación nativa de HTML5 del formulario (muy útil durante fases de prueba o desarrollo).</td>
</tr>
</tbody>
</table>

> [!NOTE]
> **Nota sobre action="mailto:..." :**
>
> En apuntes antiguos se enseñaba a enviar formularios directamente por correo con `mailto:`. En la web actual esto es obsoleto y desaconsejado: falla en casi todos los navegadores modernos y teléfonos móviles si no hay un cliente de correo de escritorio local configurado. Los formularios siempre se procesan mediante un script de servidor o servicio API.

#### 2. La etiqueta \<label\> y la Ergonomía Táctil

La {{< g "etiqueta" "etiqueta" >}} `<label>` asigna un texto descriptivo a un control del formulario. No es un simple texto informativo: es un **pilar de accesibilidad (WCAG) y ergonomía táctil**:

- **Accesibilidad:** Permite que los lectores de pantalla anuncien exactamente qué información debe introducir el usuario al enfocarse en el campo.
- **Ergonomía móvil:** Al hacer clic o tocar con el dedo sobre el texto del `<label>`, el navegador coloca automáticamente el cursor en el campo de texto o conmuta la casilla/radio, facilitando el uso en smartphones.

##### Vinculación explícita con el atributo `for` (Recomendada):

``` html
<!-- El valor de "for" DEBE coincidir con el "id" del control -->
<label for="usuario" class="form-label fw-semibold">
    Nombre de usuario:
</label>
<input type="text" id="usuario" name="usuario" class="form-control">
```

##### Previsualización funcional interactiva:

Nombre de usuario (haz clic en este texto):

#### 3. Controles fundamentales: La etiqueta \<input\>

La etiqueta `<input>` es un elemento vacío (sin etiqueta de cierre) cuya apariencia y comportamiento se transforman radicalmente mediante el atributo **`type`**:

| Tipo (`type`)      | Descripción y Comportamiento                                                                         | Ejemplo de Código                                  |
|--------------------|------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| `text`             | Entrada estándar de texto en una sola línea.                                                         | `<input type="text" name="nombre">`                |
| `password`         | Entrada ofuscada (los caracteres se ocultan con puntos o asteriscos).                                | `<input type="password" name="clave">`             |
| `checkbox`         | Casilla de selección múltiple (independientes entre sí). Se pueden marcar varias.                    | `<input type="checkbox" name="acepto" value="si">` |
| `radio`            | Opción excluyente. Los radios con el **mismo atributo `name`** solo permiten elegir uno a la vez.    | `<input type="radio" name="turno" value="m">`      |
| `file`             | Permite seleccionar y subir ficheros locales del usuario (requiere `enctype="multipart/form-data"`). | `<input type="file" name="cv" accept=".pdf">`      |
| `hidden`           | Control invisible para el usuario. Transmite identificadores o tokens de sesión al servidor.         | `<input type="hidden" name="token" value="xyz">`   |
| `submit` / `reset` | Botones nativos para enviar el formulario o restaurar sus valores iniciales.                         | `<input type="submit" value="Enviar">`             |

##### Mejor práctica: El elemento `<button>` frente a `<input type="submit">`

En HTML moderno es preferible utilizar el elemento contenedor **`<button type="submit">`** en lugar de `<input type="submit">`. Permite incluir contenido HTML enriquecido en su interior, como iconos vectoriales, negritas o imágenes:

``` html
<!-- Botón moderno con icono de Bootstrap integrado -->
<button type="submit" class="btn btn-primary d-flex align-items-center gap-2">
    <i class="bi bi-send-fill"></i> Enviar Solicitud
</button>
```

#### 4. La Revolución de Tipos Nativos en HTML5

Uno de los mayores avances de {{< g "html5" "HTML5" >}} fue la incorporación de tipos de entrada semánticos que aportan validación automática y activan el teclado adecuado en smartphones:

| Tipo HTML5 | Teclado / Interfaz en Móviles    | Validación y Características Clave                                                                                           |
|------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `email`    | Teclado optimizado con `@` y `.` | Valida automáticamente que el texto contenga una dirección de correo válida con formato `usuario@dominio.ext`.               |
| `tel`      | Teclado numérico telefónico      | Optimiza la marcación en smartphones. No aplica validación estricta por defecto por la variedad de formatos internacionales. |
| `url`      | Teclado con `/` y `.com`         | Exige que el valor comience por un protocolo válido (como `https://` o `http://`).                                           |
| `number`   | Teclado numérico con flechas     | Restringe la entrada únicamente a números. Soporta los atributos `min`, `max` y `step`.                                      |
| `date`     | Selector nativo de calendario    | Muestra el selector de fecha nativo del sistema operativo (YYYY-MM-DD), eliminando librerías JavaScript pesadas.             |
| `time`     | Selector nativo de reloj         | Permite seleccionar horas y minutos según el huso horario local del usuario.                                                 |
| `color`    | Paleta cromática gráfica         | Abre el selector de color del sistema y devuelve su valor en formato hexadecimal (p. ej. `#20c997`).                         |
| `range`    | Barra deslizante (*slider*)      | Permite seleccionar un valor continuo o gradual entre un valor `min` y `max`.                                                |
| `search`   | Botón nativo de borrado rápido   | Campo de búsqueda de texto con una cruz nativa para limpiar la consulta rápidamente.                                         |

#### 5. Validación Nativa en Cliente sin JavaScript

HTML5 permite validar la integridad de los datos directamente en el navegador antes de enviar la petición al servidor mediante atributos estándar:

**`required`** Atributo booleano que impide el envío del formulario si el campo está vacío, mostrando una burbuja de advertencia nativa. **`pattern="expresion_regular"`** Exige que el valor cumpla una expresión regular (RegEx) concreta (p. ej. DNI español: `pattern="[0-9]{8}[A-Za-z]"`). **`minlength` / `maxlength`** Limita el número mínimo y máximo de caracteres permitidos. **`min`, `max`, `step`** Fijan los límites inferior, superior y el salto numérico para tipos `number`, `range` o `date`. **`placeholder`** Muestra un texto de ejemplo en gris claro que desaparece automáticamente en cuanto el usuario comienza a escribir.

##### Ejemplo de campo con validación nativa completa:

``` html
<label for="dni" class="form-label">DNI (8 dígitos y letra):</label>
<input type="text" 
       id="dni" 
       name="dni" 
       required 
       pattern="[0-9]{8}[A-Za-z]" 
       placeholder="12345678Z" 
       title="Ocho dígitos seguidos de una letra mayúscula o minúscula" 
       class="form-control">
```

#### 6. Controles avanzados: textarea, select y datalist

##### A. Área de texto multilínea: `<textarea>`

A diferencia de `<input>`, tiene etiqueta de apertura y cierre. El texto por defecto se ubica entre ambas etiquetas (no en un atributo `value`):

``` html
<label for="observaciones" class="form-label">Observaciones:</label>
<textarea id="observaciones" name="observaciones" rows="4" class="form-control" placeholder="Escribe aquí tus comentarios..."></textarea>
```

##### B. Menús desplegables: `<select>` y `<optgroup>`

Permite elegir una opción entre varias predefinidas con `<option>`. Podemos agrupar opciones temáticas mediante `<optgroup label="...">`:

``` html
<select name="curso" class="form-select">
    <optgroup label="Grado Superior">
        <option value="daw" selected>1º Desarrollo de Aplicaciones Web (DAW)</option>
        <option value="dam">1º Desarrollo de Aplicaciones Multiplataforma (DAM)</option>
        <option value="asir">1º Administración de Sistemas en Red (ASIR)</option>
    </optgroup>
</select>
```

##### C. Sugerencias de autocompletado en HTML5: `<datalist>`

Combina la libertad de una caja de texto libre con la comodidad de un menú desplegable. El atributo `list` del `<input>` se enlaza con el `id` del `<datalist>`:

``` html
<!-- Campo de texto con lista de sugerencias dinámicas -->
<label for="navegador" class="form-label">Elige tu navegador habitual:</label>
<input type="text" id="navegador" name="navegador" list="lista-navegadores" class="form-control" placeholder="Escribe para buscar...">

<datalist id="lista-navegadores">
    <option value="Google Chrome">
    <option value="Mozilla Firefox">
    <option value="Microsoft Edge">
    <option value="Apple Safari">
    <option value="Opera">
</datalist>
```

#### 7. Agrupación semántica con \<fieldset\> y \<legend\>

En formularios extensos, las etiquetas `<fieldset>` y `<legend>` permiten agrupar lógicamente campos relacionados (como Datos Personales, Dirección de Envío y Forma de Pago), mejorando radicalmente la experiencia de usuario y la navegación con teclado y lectores de pantalla:

Datos de Acceso Correo Electrónico: Contraseña:

##### Ejercicio 21: Formulario con desplegables

Construcción de un formulario de matriculación con menús de selección y campos de texto.

[Ver Ejercicio 21](/ud02-html/ud02-practicas/)

##### Ejercicio 22: Formulario completo con validaciones

Creación de un formulario de contacto con restricciones de tamaño, límites de caracteres y tipos de datos.

[Ver Ejercicio 22](/ud02-html/ud02-practicas/)

> [!TIP]
> **Comprueba tu formulario sin ratón.** Recórrelo solo con el tabulador. Si te pierdes o no sabes qué pide un campo, a una persona que usa lector de pantalla le pasará lo mismo.

## 12. Extras: Multimedia y Componentes HTML5 {#t-12}

### 12. Extras: Multimedia Nativa y Componentes HTML5

Vídeo (`<video>`) y audio (`<audio>`) nativos sin plugins, subtítulos con `<track>`, favicons modernos, PDFs con `<object>`, redirecciones y nuevos elementos interactivos (`<details>`, `<dialog>`, `<progress>`).

#### 1. Multimedia Nativa en HTML5: \<video\> y \<audio\>

> [!NOTE]
> **El fin de Adobe Flash y los plugins propietarios**
>
> Antiguamente, para reproducir vídeo o música en una web era obligatorio instalar extensiones de terceros como Adobe Flash Player, QuickTime o Silverlight. Esto provocaba constantes agujeros de seguridad, alto consumo de batería y caídas del navegador. **Adobe Flash quedó oficialmente extinto en 2020.** En la actualidad, **{{< g "html5" "HTML5" >}} reproduce vídeo y sonido de forma 100% nativa** mediante los elementos estándar `<video>` y `<audio>`.

##### A. El elemento \<video\>

Permite incrustar clips de vídeo directamente en la página. Sus atributos principales son:

| Atributo   | Tipo                           | Función y Buenas Prácticas                                                                                                                                 |
|------------|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `controls` | Booleano                       | **Indispensable.** Muestra la interfaz de reproducción nativa (play/pausa, barra de tiempo, volumen, pantalla completa).                                   |
| `poster`   | URL de imagen                  | Imagen de portada o miniatura mostrada mientras el vídeo no se ha iniciado o está descargándose.                                                           |
| `muted`    | Booleano                       | Inicia el vídeo silenciado por defecto.                                                                                                                    |
| `autoplay` | Booleano                       | Inicia la reproducción automáticamente. : Todos los navegadores modernos **bloquean el autoplay** a menos que se incluya obligatoriamente también `muted`. |
| `loop`     | Booleano                       | Reinicia la reproducción automáticamente al llegar al final (reproducción en bucle).                                                                       |
| `preload`  | `auto` \| `metadata` \| `none` | Controla cuánto vídeo se precarga antes de que el usuario pulse reproducir (optimización de datos móviles).                                                |

##### Sintaxis recomendada con fuentes múltiples y subtítulos:

``` html
<video controls poster="../imagenes/logo.jpg" class="w-100 rounded-3 shadow-sm">
    <!-- Formato universal MP4 (códec H.264) -->
    <source src="../imagenes/video.mp4" type="video/mp4">
    
    <!-- Subtítulos accesibles en formato WebVTT -->
    <track kind="subtitles" src="subtitulos_es.vtt" srclang="es" label="Español" default>
    
    <!-- Mensaje de respaldo si el navegador no soporta HTML5 -->
    Tu navegador no soporta la reproducción nativa de vídeo HTML5.
</video>
```

##### Reproductor nativo en vivo:

Tu navegador no soporta la {{< g "etiqueta" "etiqueta" >}} video.

Clip demostrativo local (`video.mp4`)

##### B. El elemento \<audio\>

Funciona de forma análoga a `<video>` pero para pistas sonoras, música o podcasts. Los formatos estándar más admitidos son **MP3** (`audio/mpeg`), **OGG** (`audio/ogg`) y **WAV** (`audio/wav`):

``` html
<audio controls class="w-100">
    <source src="../imagenes/audio.mp3" type="audio/mpeg">
    Tu navegador no soporta la reproducción de audio.
</audio>
```

Tu navegador no soporta audio.

Pista de sonido local (`audio.mp3`)

#### 2. Incrustación de Documentos y PDFs (\<object\>)

La etiqueta `<object>` es un contenedor polivalente que permite embeber recursos multimedia o documentos externos en la página web. Su uso más destacado hoy en día es la **incrustación de documentos PDF interactivos**:

``` html
<!-- Incrustación accesible de un PDF con enlace alternativo -->
<object data="./14_guia_html.pdf" type="application/pdf" width="100%" height="320">
    <p class="small text-muted">
        Tu navegador no puede visualizar el PDF directamente.
        <a href="./14_guia_html.pdf" target="_blank">
            Descargar guía PDF aquí
        </a>.
    </p>
</object>
```

Visualizador no disponible. [Abrir PDF](https://lorenalresusta.github.io/LM/html/archivos/14_guia_html.pdf).

##### Ejercicio 25: Proyecto multimedia integrado

Creación de una página temática integrando vídeo local, pista de audio y un documento PDF embebido.

[Ver Ejercicio 25](/ud02-html/ud02-practicas/)

#### 3. Metadatos del encabezado: Favicon y Redirección

##### A. El Favicon Moderno (Icono de la Pestaña)

El favicon es el icono identificativo que aparece en la pestaña del navegador y en los marcadores favoritos. En HTML5 moderno se admiten imágenes vectoriales SVG (nítidas en cualquier pantalla retina) y archivos PNG de alta resolución:

``` html
<!-- Favicon moderno vectorial (SVG) -->
<link rel="icon" type="image/svg+xml" href="imagenes/icono.svg">

<!-- Favicon estándar en formato PNG -->
<link rel="icon" type="image/png" sizes="32x32" href="imagenes/favicon-32x32.png">

<!-- Respaldo clásico para navegadores antiguos (.ico) -->
<link rel="alternate icon" href="favicon.ico">
```

![Ejemplo de icono en la barra de pestañas del navegador](https://lorenalresusta.github.io/LM/html/imagenes/icono_barra.png)

Figura 1. Visualización del icono corporativo en la pestaña del explorador.

##### Ejercicio 23: Incorporación de Favicon

Asignación de un icono personalizado en la cabecera para identificar la pestaña web.

[Ver Ejercicio 23](/ud02-html/ud02-practicas/)

##### B. Redirección automática con `<meta http-equiv="refresh">`

Permite indicar al navegador que espere un determinado número de segundos y cargue automáticamente una nueva página web:

``` html
<!-- Redirige a la web del instituto transcurridos 10 segundos -->
<meta http-equiv="refresh" content="10;url=https://www.iessanvicente.com">
```

> [!WARNING]
> **Recomendación WCAG de Accesibilidad**
>
> Los lectores de pantalla y usuarios con dificultades de lectura pueden desorientarse si la página salta de golpe. Si se usa una redirección por metaetiqueta, siempre se debe conceder un tiempo prudencial (al menos 10 segundos) e incluir un enlace visible manual en el texto de la página por si la redirección falla.

##### Ejercicio 24: Redirección automática con temporizador

Página informativa con aviso visual que se redirige automáticamente al portal escolar a los 10 segundos.

[Ver Ejercicio 24](/ud02-html/ud02-practicas/)

#### 4. Nuevos Componentes Interactivos Nativos en HTML5

HTML5 estandarizó controles interactivos que antes obligaban a programar complejas funciones de {{< g "javascript" "JavaScript" >}}:

##### A. Desplegables y Acordeones Nativos: \<details\> y \<summary\>

Crea un componente plegable interactivo accesible por teclado de forma 100% nativa, sin necesidad de librerías ni scripts:

``` html
<details class="p-3 bg-light border rounded">
    <summary class="fw-bold text-primary">
        ¿Qué titulación obtengo con este ciclo?
    </summary>
    <p class="small mt-2 mb-0">
        Obtienes el título oficial de Técnico Superior 
        en Desarrollo de Aplicaciones Web (DAW).
    </p>
</details>
```

¿Qué titulación obtengo con este ciclo? (Haz clic para abrir)

Obtienes el título oficial de Técnico Superior en Desarrollo de Aplicaciones Web (DAW). ¡Funciona sin una sola línea de JavaScript!

##### B. Indicadores de Medición y Avance: \<progress\> y \<meter\>

**`<progress value="70" max="100">`** Representa el grado de finalización de una tarea (p. ej. subida de un archivo o progreso en un examen). Progreso del temario: 70%

**`<meter value="8" min="0" max="10">`** Representa un valor dentro de un rango conocido (p. ej. uso de disco, calificación académica o nivel de batería). Nota del proyecto: 8.5 / 10

##### C. Fechas Semánticas Legibles por Máquinas: \<time\>

Permite asociar una fecha legible para personas con un formato estandarizado ISO 8601 interpretable por motores de búsqueda y calendarios:

``` html
<p>
    La entrega final será el 
    <time datetime="2026-06-15T12:00:00" class="fw-bold text-primary">
        15 de junio de 2026 a mediodía
    </time>.
</p>
```

## 13. De XHTML al Estándar Vivo HTML5 {#t-13}

### 13. De XHTML al Estándar Vivo HTML5

Evolución de los {{< g "lenguajemarcas" "lenguajes de marcas" >}} en la web: la reformulación estricta en XHTML, la bifurcación histórica del {{< g "w3c" "W3C" >}} y WHATWG, la semántica estructural y las buenas prácticas modernas.

#### 1. ¿Qué fue XHTML? La convergencia entre HTML y XML

A finales de los años 90, el lenguaje **HTML 4.01** era extremadamente permisivo: los navegadores interpretaban código lleno de errores sintácticos ({{< g "etiqueta" "etiquetas" >}} sin cerrar, mayúsculas y minúsculas mezcladas, comillas ausentes).

En enero del año 2000, el consorcio W3C publicó **XHTML 1.0** (*Extensible Hypertext Markup Language*). Su objetivo fue **reformular HTML aplicando las reglas sintácticas estrictas de XML**, permitiendo integrar tecnologías como MathML (fórmulas matemáticas) y SVG (gráficos vectoriales).

##### Las declaraciones DTD obligatorias en XHTML 1.0:

``` html
<!-- XHTML 1.0 Strict: No tolera etiquetas de presentación ni atributos obsoletos -->
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
  "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">

<!-- XHTML 1.0 Transitional: Modo transicional con soporte de estilos en línea -->
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
  "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
```

Además, la etiqueta `<html>` exigía declarar el espacio de nombres XML: `<html xmlns="http://www.w3.org/1999/xhtml" lang="es" xml:lang="es">`.

##### Las 5 reglas sintácticas de oro de XHTML:

1.  **Minúsculas obligatorias:** Todas las etiquetas y nombres de atributos deben escribirse en minúsculas (p. ej. `<body>`, no `<BODY>`).
2.  **Cierre obligatorio de todos los elementos:** Los elementos normales deben llevar su etiqueta de cierre (`<p>...</p>`) y los elementos vacíos deben cerrarse sobre sí mismos con una barra final (p. ej. `<br />` o `<img src="..." alt="..." />`).
3.  **Anidamiento riguroso:** Las etiquetas deben cerrarse en el orden inverso al que se abrieron (prohibido cruzar etiquetas como `<b><i>texto</b></i>`).
4.  **Comillas obligatorias en todos los atributos:** Todos los valores deben encerrarse entre comillas dobles (p. ej. `class="destacado"`, no `class=destacado`).
5.  **Prohibición de atributos booleanos minimizados:** Los atributos sin valor deben declararse explícitamente asignándose su propio nombre (p. ej. `checked="checked"` o `disabled="disabled"`).

#### 2. La Gran Bifurcación: Por qué fracasó XHTML y nació HTML5

El callejón sin salida: XHTML 2.0

El W3C quiso llevar la pureza de XML al extremo diseñando **XHTML 2.0**, el cual rompía totalmente la compatibilidad con todas las páginas web previas.

Además, el procesamiento XML puro provocaba el temido **"Yellow Screen of Death"**: si una página web tenía una sola etiqueta sin cerrar o un símbolo `&` sin escapar, el navegador se negaba a mostrar la web entera, presentando una pantalla amarilla de error.

Para la Web real de millones de páginas comerciales y usuarios cotidianos, este enfoque era insostenible.

El Enfoque Pragmático: El nacimiento del WHATWG

En 2004, ingenieros de **Apple, Mozilla y Opera** crearon el **WHATWG** (*Web Hypertext Application Technology Working Group*) para diseñar un estándar basado en la realidad de la Web:

- **"Don't break the Web":** Compatibilidad absoluta hacia atrás.
- **Plataforma de aplicaciones:** Vídeo nativo, almacenamiento local, APIs interactivas y {{< g "formulario" "formularios" >}} avanzados.
- **Tolerancia de errores estandarizada:** Especificar cómo deben reaccionar los navegadores ante fallos de sintaxis.

Este proyecto se convirtió en la base de {{< g "html5" "HTML5" >}}.

> [!TIP]
> **La Unificación: WHATWG HTML Living Standard (2019 - Presente)**
>
> En mayo de 2019, el consorcio W3C y el WHATWG firmaron un acuerdo definitivo: el W3C reconoció al WHATWG como el organismo rector y unificó sus esfuerzos bajo un único estándar continuo: el **WHATWG HTML Living Standard**. Ya no existen versiones estáticas fijas (no habrá un "HTML6"); HTML es ahora una especificación viva que evoluciona de manera fluida y consensuada entre todos los navegadores.

#### 3. Sintaxis en HTML5: Flexibilidad técnica vs. Buenas Prácticas

A nivel técnico, el motor de análisis sintáctico de HTML5 es extraordinariamente flexible (permite omitir comillas en atributos simples o no cerrar etiquetas de elementos vacíos). Sin embargo, **la industria del desarrollo web moderno exige escribir código limpio y disciplinado** (estilo XHTML):

| Característica          | Permitido por el parser HTML5                   | Buena Práctica Profesional (Industria / React / Vue)                                                                                             |
|-------------------------|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Doctype                 | `<!doctype html>` (insensible a mayúsculas)     | `<!DOCTYPE html>` en mayúsculas al inicio de la línea 1.                                                                                         |
| Minúsculas / Mayúsculas | `<DIV>` o `<div>` son interpretados igual       | **Siempre minúsculas:** `<div class="menu">`.                                                                                                    |
| Comillas en atributos   | `<input type=text>` funciona si no hay espacios | **Siempre con comillas dobles:** `<input type="text">`.                                                                                          |
| Elementos vacíos (void) | `<img src="...">` (la barra `/>` es opcional)   | En HTML5 puro es habitual escribir `<img src="..." alt="...">`; en entornos con compiladores JSX/React se escribe `<img src="..." alt="..." />`. |
| Atributos booleanos     | `<input type="checkbox" checked>`               | Se utiliza la forma booleana moderna limpia: `required`, `disabled`, `checked`.                                                                  |

#### 4. Comparativa Visual: Estructura HTML4 frente a HTML5

La gran aportación de HTML5 al desarrollo de software fue dotar al código de **significado semántico intrínseco**:

##### HTML 4: Maquetación mediante \<div\> (Divitis)

![Esquema estructural de HTML4 con capas div genéricas](https://lorenalresusta.github.io/LM/html/imagenes/html4.png)

Estructura genérica dependiente de identificadores arbitrarios sin semántica universal.

##### HTML5: Estructura Semántica Estándar

![Esquema estructural de HTML5 con header, nav, main, section, article, aside y footer](https://lorenalresusta.github.io/LM/html/imagenes/html5.png)

Estructura semántica nativa reconocida inmediatamente por motores de búsqueda y lectores accesibles.

##### El elemento \<hgroup\> en la especificación actual de WHATWG:

El elemento `<hgroup>` permite agrupar un título principal (`<h1>` a `<h6>`) con uno o varios párrafos que funcionan como subtítulo, epígrafe o eslogan de la sección:

``` html
<hgroup>
    <h1>Lenguajes de Marcas</h1>
    <p>Fundamentos del Desarrollo Web y Gestión de la Información</p>
</hgroup>
```

#### 5. Referencias Oficiales y Recursos de Aprendizaje

Para consultar la referencia canónica de cada elemento o validar documentos conforme a los estándares de la industria:

##### WHATWG HTML

La especificación viva oficial mantenida por los desarrolladores de navegadores.

[Ver estándar WHATWG](https://html.spec.whatwg.org/multipage/)

##### MDN Web Docs

La mejor guía de referencia, tutoriales y compatibilidad de navegadores mantenida por Mozilla.

[Documentación MDN](https://developer.mozilla.org/es/docs/Web/HTML)

##### Validador W3C

El servicio oficial Nu Html Checker para auditar la validez sintáctica de tus documentos.

[Abrir Validador W3C](https://validator.w3.org/nu/)

{{< practicaen "ud02-html/ud02-practicas#p-14" "ud02-html/ud02-practicas#p-15" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD2](/ud02-html/ud02-juego/): quiz, parejas y caza de errores.

## 16. Bibliografía y Enlaces de Referencia {#t-16}

### 16. Bibliografía y Enlaces de Referencia

Colección de estándares oficiales, documentación técnica, herramientas de validación, plataformas de recursos libres y bibliografía recomendada.

#### 1. Estándares Oficiales y Documentación Canónica

##### WHATWG HTML Living Standard

La especificación oficial y continua del lenguaje HTML mantenida conjuntamente por los fabricantes de navegadores.

[Consultar estándar WHATWG](https://html.spec.whatwg.org/multipage/)

##### MDN Web Docs (Mozilla Developer Network)

La mejor y más completa documentación técnica, guías prácticas y tablas de compatibilidad entre navegadores.

[Abrir MDN Web Docs (Español)](https://developer.mozilla.org/es/docs/Web/HTML)

#### 2. Herramientas de Validación y Accesibilidad

##### W3C Nu Html Checker

Servicio oficial del W3C para validar la sintaxis y detectar errores en tus páginas web.

[Validador W3C](https://validator.w3.org/nu/)

##### WAVE Accessibility Tool

Suite de auditoría para verificar el cumplimiento de las pautas de accesibilidad WCAG.

[Auditoría WAVE](https://wave.webaim.org/)

##### PageSpeed Insights

Herramienta de Google para auditar rendimiento, Core Web Vitals y tiempos de carga.

[PageSpeed Insights](https://pagespeed.web.dev/)

#### 3. Cursos, Tutoriales y Recursos Multimedia

##### Vídeo Curso del IES Mare Nostrum

Lista de reproducción didáctica impartida por el profesor José Ramón García sobre Lenguajes de Marcas.

[Ver Curso en YouTube](https://www.youtube.com/watch?v=DJ69Cfb5pHo&list=PLPkovh3qdf3DDlbbQRr_Wr0t2Z-a6x_GS)

##### LibrosWeb: Introducción a XHTML / HTML

Manual online abierto con fundamentos teóricos y explicaciones paso a paso de los conceptos básicos.

[Leer en LibrosWeb](https://librosweb.es/libro/xhtml/)

#### 4. Iconografía, Favicons y Recursos Libres

##### Bootstrap Icons

Más de 2.000 iconos vectoriales SVG gratuitos integrables con una sola línea de código.

[Explorar Iconos](https://icons.getbootstrap.com/)

##### Favicon.io

Generador gratuito de favicons modernos en formatos PNG, ICO y SVG a partir de texto o logos.

[Generar Favicon](https://favicon.io/)

##### SVGRepo

Repositorio de miles de gráficos e iconos vectoriales SVG con licencia comercial libre.

[Buscar Vectores](https://www.svgrepo.com/)

#### 5. Bibliografía y Manuales Impresos Recomendados

**Manual HTML y CSS para descargar e imprimir** Por Daniel Clemente Laboreo. Formato A3 / PDF condensado de alta utilidad para consulta rápida. [Descargar PDF](https://www.danielclemente.com/html/tuto-xhtml_a3.pdf) **Lenguajes de Marcas y Sistemas de Gestión de Información (Editorial Garceta)** ISBN: 978-84-1545-217-1. Manual de consulta para ciclos formativos de grado superior. [Editorial Garceta](https://www.garceta.es) **Lenguajes de Marcas y Sistemas de Gestión de Información (Editorial Síntesis)** Disponible en formato impreso y libro electrónico oficial para el currículo de ASIR, DAM y DAW. [Editorial Síntesis](https://www.sintesis.com/administraci%C3%B3n%20de%20sistemas%20inform%C3%A1ticos%20en%20red-340/lenguajes%20de%20marcas%20y%20sistemas%20de%20gesti%C3%B3n%20de%20informaci%C3%B3n-ebook-2549.html)
