+++
title = "4. Formato del Texto y Semántica en Línea"
weight = 4
aliases = ["/html/archivos/04_formato.html"]
+++

En el desarrollo web moderno, **HTML aporta significado semántico** mientras que **{{< g "css" "CSS" >}} define la apariencia estética** (fuentes, tamaños y colores). En este tema aprenderás a utilizar las {{< g "etiqueta" "etiquetas" >}} de texto en línea de {{< g "html5" "HTML5" >}} según su propósito real.

## 1. Negrita e Importancia: `<strong>` vs `<b>`

Aunque visualmente ambos elementos ponen el texto en negrita por defecto en la mayoría de navegadores, **tienen significados semánticos completamente distintos**:

#### \<strong\> (Importancia semántica)

Indica que el texto tiene una **importancia seria, urgencia o gravedad**. Los lectores de pantalla para personas con discapacidad visual cambian el tono de voz para remarcar esta advertencia.

\<p\>\<strong\>Atención:\</strong\> Guarde su trabajo.\</p\>

#### \<b\> (Resalte estilístico)

Llama la atención visual sobre una palabra clave o nombre propio **sin conferirle mayor importancia semántica**. No altera el tono de los lectores de pantalla.

\<p\>El nuevo modelo \<b\>Aero-X\</b\> ya está disponible.\</p\>

## 2. Cursiva y Énfasis: `<em>` vs `<i>`

De igual manera, la cursiva o itálica tiene dos dimensiones en HTML5:

#### \<em\> (Énfasis entonativo)

Representa un **énfasis vocal que altera el significado** de una oración según la palabra destacada:

\<p\>Yo \<em\>no\</em\> dije que vinieras hoy.\</p\>

#### \<i\> (Voz o tono alternativo)

Aplica cursiva a expresiones en **idiomas extranjeros** (*ad hoc*, *software*), términos técnicos, pensamientos de personajes o nombres científicos (*Homo sapiens*).

\<p\>El término \<i\>online\</i\> es de uso común.\</p\>

## 3. Resaltado, correcciones y letra pequeña

| Etiqueta          | Propósito semántico                                                                           | Ejemplo en código                                 | Resultado visual                   |
|-------------------|-----------------------------------------------------------------------------------------------|---------------------------------------------------|------------------------------------|
| `<mark>`          | Texto resaltado o destacado por relevancia en el contexto (efecto marcador fluorescente).     | `<mark>aprobado</mark>`                           | <span class="mark">aprobado</span> |
| `<s>`             | Contenido que ya **no es exacto o vigente**, como un precio antiguo rebajado.                 | `Antes <s>50€</s> 29€`                            | Antes ~~50€~~ 29€                  |
| `<del>` y `<ins>` | Edición y revisión de documentos: `<del>` representa texto eliminado e `<ins>` texto añadido. | `<del>Lunes</del> <ins>Martes</ins>`              | ~~Lunes~~ <u>Martes</u>            |
| `<small>`         | Comentarios secundarios, descargos de responsabilidad legal, licencias y avisos de copyright. | `<small>Términos legales</small>`                 | Términos legales                   |
| `<abbr>`          | Abreviaturas y siglas. El atributo `title` ofrece la descripción completa al pasar el ratón.  | `<abbr title="Cascading Style Sheets">CSS</abbr>` | CSS                                |
| `<sub>`           | Subíndice tipográfico para fórmulas químicas y matemáticas.                                   | `H<sub>2</sub>O`                                  | H<sub>2</sub>O                     |
| `<sup>`           | Superíndice tipográfico para potencias matemáticas u ordinales.                               | `x<sup>2</sup> + 1<sup>er</sup>`                  | x<sup>2</sup> + 1<sup>er</sup>     |

## 4. Términos técnicos y código: `<code>`, `<kbd>` y `<samp>`

HTML5 dispone de etiquetas específicas para documentación de informática y desarrollo:

- `<code>`: Fragmento de código fuente o nombre de variable en línea (ej. `let contador = 0;`).
- `<kbd>`: Representa una tecla o atajo del teclado que el usuario debe pulsar (ej. <span class="kbd">Ctrl</span> + <span class="kbd">C</span> para copiar).
- `<samp>`: Muestra una salida literal o mensaje generado por un programa o terminal (ej. `404 Not Found`).

Pulsa <span class="kbd">Ctrl</span> + <span class="kbd">S</span> para guardar la función `calcularTotal()`. Si hay un error, la consola devolverá `ReferenceError: x is not defined`.

## 5. Etiquetas obsoletas del pasado (y su sustitución con CSS)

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

![Nombres de colores web oficiales](../../html/imagenes/colores.png)

### Ejercicio 2: Formato y semántica de texto

Aplica las etiquetas semánticas de énfasis (`strong`, `em`), resaltado (`mark`), subíndices, superíndices y abreviaturas.

[Ir al Ejercicio 2](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_02)
