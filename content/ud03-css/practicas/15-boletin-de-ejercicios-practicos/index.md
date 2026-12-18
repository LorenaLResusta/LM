+++
title = "15. Boletín de Ejercicios Prácticos"
weight = 15
aliases = ["/css/archivos/17_ejercicios.html"]
+++

{{< repasa "ud03-css/teoria/03-reglas-y-selectores-en-css" "ud03-css/teoria/04-criterios-de-seleccion-y-combinadores" "ud03-css/teoria/05-herencia-cascada-y-especificidad-en-css" "ud03-css/teoria/07-tipografia-y-estilos-de-texto-en-css" "ud03-css/teoria/10-diseno-visual-i-modelo-de-cajas-y-posicion" "ud03-css/teoria/11-diseno-visual-ii-flotantes-overflow-y-border-image" "ud03-css/teoria/12-maquetacion-de-paginas-web-homepages" "ud03-css/teoria/13-diseno-web-adaptativo-y-responsive" >}}

Colección progresiva de retos prácticos para dominar la {{< g "especificidad" "cascada" >}}, {{< g "selector" "selectores" >}}, {{< g "cajas" "modelo de cajas" >}}, maquetación adaptativa y {{< g "bootstrap" "Bootstrap" >}} 5.

[Ver Versión Resuelta](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/)

## Estilos en línea (Atributo style) {#ej_01}

Partiendo del documento HTML base, aplica un estilo {{< g "css" "CSS" >}} al primer párrafo utilizando el método de estilo en línea mediante el atributo `style`. El formato consistirá en asignar color verde y un tamaño de fuente de 15 puntos.

Código CSS / Ejemplo: `ejercicio1.html`

``` css
color: green; font-size: 15pt;
```

> **Nota: Punto clave didáctico**
>
> El formato se aplica exclusivamente al primer párrafo porque el atributo `style` tiene ámbito estrictamente local en la {{< g "etiqueta" "etiqueta" >}} donde se declara.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/01.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_01)

## Hoja de estilo interna (\<style\> en \<head\>) {#ej_02}

Manteniendo el estilo en línea del ejercicio 1 en el primer párrafo, añade una hoja de estilo interna en la cabecera `<head>` que asigne a todos los párrafos (`p`) color rojo y tamaño de fuente de 8 puntos.

Código CSS / Ejemplo: `ejercicio2.html`

``` css
p {
    color: red; /* Color rojo */
    font-size: 8pt; /* Tamaño de letra 8 puntos */
}
```

> **Nota: Punto clave didáctico**
>
> Todos los párrafos se colorean de rojo con tamaño 8pt excepto el primero, que sigue siendo verde y de 15pt. Esto demuestra que los estilos en línea tienen mayor especificidad y prevalecen sobre las reglas de etiqueta de una hoja interna.

[Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/02.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_02)

## Hoja de estilo externa y orden de cascada {#ej_03}

Crea un archivo externo llamado `estilos.css` con reglas para los párrafos (color azul, sangría de 2em y alineación derecha). Guarda una copia del ejercicio anterior como `ejercicio3.html` y vincula la hoja externa. Comprueba qué ocurre al enlazar la hoja externa antes o después de la hoja interna.

Código CSS / Ejemplo: `ejercicio3.html / estilos.css`

``` css
p { 
    color: blue; /* Color azul */
    text-indent: 2em; /* Sangría de dos caracteres */
    text-align: right; /* Alineado a la derecha */
}
```

> **Nota: Punto clave didáctico**
>
> A igualdad de especificidad de selector (ambas reglas usan el selector de etiqueta `p`), prevalece la última regla leída por el navegador según el orden del código HTML.

[Externa primero, interna después](../../css/ejercicios/resueltos/aprendizaje/resultado/03.png) [Interna primero, externa después](../../css/ejercicios/resueltos/aprendizaje/resultado/03_2.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_03)

## Selector de Identificador (#id) {#ej_04}

Partiendo de `codigo_html_base.html`, aplica un estilo CSS al cuarto párrafo utilizando un identificador (`id="p4"`). El estilo debe asignar color verde y un tamaño de letra de 15 puntos. Almacena las reglas en una hoja externa `ejercicio4.css` enlazada a `ejercicio4.html`.

Código CSS / Ejemplo: `ejercicio4.html / ejercicio4.css`

``` css
#p4 {
    color: green; 
    font-size: 15pt;
}
```

> **Nota: Punto clave didáctico**
>
> El selector de identificador (prefijo `#`) se aplica únicamente al elemento cuyo atributo `id` coincide exactamente. Cada ID debe ser único por documento HTML.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/04.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_04)

## Selector de Clase y Selección de Elementos Impares {#ej_05}

Partiendo de `codigo_html_base.html`, aplica un estilo a los párrafos impares del documento. El estilo asignará color azul y tamaño de fuente de 7 puntos. Puedes resolverlo mediante una clase (`class="impar"`) o utilizando la pseudoclase estructural `:nth-child(odd)` en una hoja externa `ejercicio5.css`.

Código CSS / Ejemplo: `ejercicio5.html / ejercicio5.css`

``` css
.impar, p:nth-child(odd) {
    color: blue; 
    font-size: 7pt;
}
```

> **Nota: Punto clave didáctico**
>
> Las clases permiten reutilizar el mismo formato en múltiples elementos a lo largo de una página. Como alternativa moderna, `:nth-child(odd)` permite automatizar la selección impar sin alterar el marcado HTML.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/05.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_05)

## Pseudoclases de Enlace (:link, :visited, :hover, :active) {#ej_06}

Aplica estilos en `ejercicio6.css` a todos los {{< g "hipervinculo" "hipervínculos" >}} del documento base siguiendo la regla mnemotécnica LVHA: enlaces no visitados en rojo (`red`), visitados en verde (`green`), al situar el ratón encima en azul (`blue`) y en el instante de hacer clic en amarillo (`yellow`).

Código CSS / Ejemplo: `ejercicio6.html / ejercicio6.css`

``` css
a:link { color: red; } /* Enlace no visitado */
a:visited { color: green; } /* Enlace visitado */
a:hover { color: blue; } /* Cursor encima */
a:active { color: yellow; } /* Al hacer clic */
```

> **Nota: Punto clave didáctico**
>
> El orden LVHA (Link, Visited, Hover, Active) es imprescindible. Si `:hover` se situara antes de `:visited`, un enlace visitado nunca mostraría el efecto hover al pasar el cursor.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/06.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_06)

## Pseudoelemento ::first-letter (Letra Capital) {#ej_07}

Aplica estilos en `ejercicio7.css` para crear letras capitulares tipográficas: la primera letra de cada párrafo debe tener un tamaño de 18 puntos, y la primera letra de cada encabezado `<h3>` debe tener un tamaño de 22 puntos.

Código CSS / Ejemplo: `ejercicio7.html / ejercicio7.css`

``` css
p::first-letter {
    font-size: 18pt;
}
h3::first-letter {
    font-size: 22pt;
}
```

> **Nota: Punto clave didáctico**
>
> Los pseudoelementos (sintaxis estándar CSS3 con doble dos puntos `::`) permiten formatear partes virtuales del texto sin necesidad de añadir etiquetas `<span>` adicionales en el código HTML.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/07.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_07)

## Herencia y forzado con inherit {#ej_08}

Aplica al elemento `body` letra de color rojo y un borde sólido de 3px en `ejercicio8.css`. Observa que los párrafos heredan el color pero no el borde. A continuación, añade la regla `border: inherit;` a los párrafos para forzar la herencia del borde.

Código CSS / Ejemplo: `ejercicio8.html / ejercicio8.css`

``` css
body {
    color: red;
    border: 3px solid red;
}
p {
    border: inherit;
}
```

> **Nota: Punto clave didáctico**
>
> Las propiedades de fuente y texto son heredables por defecto. Las propiedades del modelo de caja (`border`, `margin`, `padding`, `background`) no son heredables de forma natural; deben forzarse explícitamente mediante el valor `inherit`.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/08.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_08)

## Maquetación clásica con flotantes (float y clear) {#ej_09}

Guarda el HTML base como `ejercicio9.html` agrupando el contenido en dos capas contenedoras (`#capa1` y `#capa2`). Elabora cuatro hojas externas (`ejercicio9a.css` a `9d.css`) comprobando las combinaciones de flotación: 9a (Capa 1 flotando a la derecha), 9b (Capa 1 flotando a la izquierda), 9c (Ambas capas flotando a izquierda y derecha), y 9d (Capa 1 a la izquierda y Capa 2 con `clear: both`).

Código CSS / Ejemplo: `ejercicio9.html / ejercicio9a.css ... ejercicio9d.css`

``` css
/* 9a */ #capa1 { float: right; background-color: yellow; }
/* 9b */ #capa1 { float: left; background-color: yellow; }
/* 9c */ #capa1 { float: left; } #capa2 { float: right; }
/* 9d */ #capa1 { float: left; } #capa2 { clear: both; }
```

> **Nota: Punto clave didáctico**
>
> `clear: both` interrumpe el flujo flotante anterior obligando a la caja a posicionarse verticalmente por debajo de cualquier elemento flotado previo.

[codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado 09a](../../css/ejercicios/resueltos/aprendizaje/resultado/09a.png) [Resultado 09b](../../css/ejercicios/resueltos/aprendizaje/resultado/09b.png) [Resultado 09c](../../css/ejercicios/resueltos/aprendizaje/resultado/09c.png) [Resultado 09d](../../css/ejercicios/resueltos/aprendizaje/resultado/09d.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_09)

## Análisis de esquema web con float y clear {#ej_10}

Analiza la arquitectura clásica de un sitio web con cabecera, dos columnas adyacentes y pie de página. Responde a las tres preguntas técnicas en un documento `ejercicio10.txt`:

1.  ¿Cuántas capas se emplean en el HTML, cuáles son sus nombres y si usan clases o identificadores?
2.  ¿Qué tipo de hoja de estilos se emplea y qué ventajas ofrece para pruebas?
3.  ¿Qué mecanismo CSS permite que las columnas se coloquen lado a lado y qué propiedad evita que el pie de página se solape?

Código CSS / Ejemplo: `ejercicio10.txt`

``` css
/* Estructura básica analizada */
.header, .footer { width: 100%; }
.nav { float: left; width: 25%; }
.section { float: left; width: 75%; }
.footer { clear: both; }
```

> **Nota: Punto clave didáctico**
>
> En la maquetación clásica basada en flotantes, el pie de página siempre debe incluir `clear: both;` para evitar colapsar con las columnas flotantes superiores.

[Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/10.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_10)

## Maquetación estructurada: Portal 'El Rincón del Pirata' {#ej_11}

Construye una página web completa estructurada en contenedores semánticos (cabecera, menú lateral, zona de contenido principal y pie de página). Aplica fondos de color, tipografía estilizada, bordes redondeados y posiciona adecuadamente la imagen temática facilitada.

Código CSS / Ejemplo: `ejercicio11.html / ejercicio11.css`

``` html
<div class="contenedor">
    <header><h1>El Rincón del Pirata</h1></header>
    <nav><!-- Enlaces de navegación --></nav>
    <main><img src="pirata.png" alt="Pirata"><p>...</p></main>
    <footer><p>&copy; 2024 LMSGI</p></footer>
</div>
```

> **Nota: Punto clave didáctico**
>
> El uso de un contenedor central centrado horizontalmente con `margin: 0 auto;` proporciona una lectura óptima y un diseño ordenado.

[Imagen pirata.png](../../css/ejercicios/resueltos/aprendizaje/soluciones/img/pirata.png) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/11.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_11)

## Portal integrador de ejercicios con barra de navegación {#ej_12}

Crea una página de índice o portal integrador que reúna y enlace todos los ejercicios realizados en la unidad. La interfaz debe incluir una cabecera con imágenes decorativas (`logo.png` y `img_tree.png`), un menú de navegación estilizado a partir de listas `<ul>` y una zona de bienvenida.

Código CSS / Ejemplo: `ejercicio12.html / ejercicio12.css`

``` html
<nav class="menu-navegacion">
    <ul>
        <li><a href="ejercicio1.html">Ejercicio 1</a></li>
        <li><a href="ejercicio2.html">Ejercicio 2</a></li>
        <!-- ... -->
    </ul>
</nav>
```

> **Nota: Punto clave didáctico**
>
> Los menús horizontales y verticales se construyen semánticamente a partir de listas desordenadas eliminando la viñeta con `list-style: none;` y transformando los enlaces en bloques con `display: block;`.

[Imágenes: logo.png e img_tree.png](../../css/ejercicios/resueltos/aprendizaje/soluciones/img/logo.png) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/12.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_12)

## Diseño web adaptativo con Media Queries {#ej_13}

Partiendo de la plantilla HTML proporcionada, implementa una hoja de estilo adaptativa con reglas `@media` que restructure el layout según el ancho del dispositivo: disposición a una sola columna en pantallas móviles estrechas y dos columnas en pantallas de escritorio medianas y grandes.

Código CSS / Ejemplo: `13_adaptativo.html / 13_adaptativo.css`

``` css
@media screen and (min-width: 768px) {
    #columna_izquierda { float: left; width: 65%; }
    #columna_derecha { float: right; width: 30%; }
}
```

> **Nota: Punto clave didáctico**
>
> La directiva `@media (min-width: ...)` sigue la filosofía *mobile-first*: se define primero el diseño fluido para móviles y se añaden capas de complejidad según aumenta el ancho de la pantalla.

[13_adaptativo_html.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/13_adaptativo_html.html) [Resultado en diferentes viewports](../../css/ejercicios/resueltos/aprendizaje/resultado/13.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_13)

## Reorganización de cajas con Media Queries y CSS Grid {#ej_14}

Utilizando las cuatro cajas del documento base proporcionado, elabora una hoja de estilo con Media Queries o CSS Grid que configure tres disposiciones visuales según la anchura de la ventana:

- **Móvil (\< 600px):** 1 columna apilada verticalmente.
- **Tablet (600px - 992px):** Rejilla 2x2 equilibrada.
- **Escritorio (\> 992px):** Las cuatro cajas alineadas en horizontal o en distribución asimétrica.

Código CSS / Ejemplo: `14_media_queries_grid.html`

``` css
/* Con CSS Grid adaptativo */
.contenedor-cajas {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 1rem;
}
```

> **Nota: Punto clave didáctico**
>
> CSS Grid permite controlar filas y columnas de manera bidimensional y reordenar áreas visuales con `grid-template-areas` sin tocar el marcado HTML.

[14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Especificación y Resultado PDF](../../css/ejercicios/resueltos/aprendizaje/resultado/14_media_queries_grid.pdf) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_14)

## Distribución flexible con Flexbox (flex-grow y flex-wrap) {#ej_15}

Con el mismo documento base de 4 cajas, implementa un contenedor Flexbox (`display: flex; flex-wrap: wrap;`) que satisfaga estas condiciones:

- Las dos cajas centrales ocupan el doble de tamaño que las laterales (proporción `flex-grow: 2` frente a `flex-grow: 1`).
- Cajas laterales con fondo gris y centrales amarillo-anaranjado.
- Anchura mínima de 200px para las laterales y 300px para las centrales (`flex-basis` o `min-width`) para forzar su redistribución fluida en pantallas pequeñas.

Código CSS / Ejemplo: `15_flexbox.html`

``` css
.caja-lateral {
    flex-grow: 1;
    min-width: 200px;
    background-color: #ccc;
}
.caja-central {
    flex-grow: 2;
    min-width: 300px;
    background-color: #fca311;
}
```

> **Nota: Punto clave didáctico**
>
> Flexbox es ideal para layouts unidimensionales donde los elementos deben encogerse, crecer y saltar de línea automáticamente según el espacio libre.

[14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Especificación y Resultado PDF](../../css/ejercicios/resueltos/aprendizaje/resultado/15_flexbox.pdf) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_15)

## Maquetación adaptativa con el sistema de rejilla de Bootstrap 5 {#ej_16}

Partiendo del documento de 4 cajas, elimina los estilos manuales de posición y aplica las clases de rejilla de 12 columnas de Bootstrap 5 (`container`, `row`, `col-*`) cumpliendo:

- En pantallas grandes (`lg` o superior ≥ 992px): las 4 cajas en una sola fila (3 columnas cada una: `col-lg-3`).
- En pantallas medianas (`sm` y `md` ≥ 576px): las cajas agrupadas de 2 en 2 (6 columnas cada una: `col-sm-6`).
- En pantallas móviles (\< 576px): cada caja ocupa el ancho completo (`col-12`).
- Separación uniforme con gutters (`g-3`).

Código CSS / Ejemplo: `16_bootstrap.html`

``` html
<div class="container my-4">
    <div class="row g-3">
        <div class="col-12 col-sm-6 col-lg-3"><div class="p-4 bg-primary text-white rounded">Caja 1</div></div>
        <div class="col-12 col-sm-6 col-lg-3"><div class="p-4 bg-success text-white rounded">Caja 2</div></div>
        <div class="col-12 col-sm-6 col-lg-3"><div class="p-4 bg-warning text-dark rounded">Caja 3</div></div>
        <div class="col-12 col-sm-6 col-lg-3"><div class="p-4 bg-danger text-white rounded">Caja 4</div></div>
    </div>
</div>
```

> **Nota: Punto clave didáctico**
>
> El sistema de 12 columnas de Bootstrap es aditivo y móvil-primero. Si omites el breakpoint \`xs\`, \`col-12\` es el comportamiento predeterminado implícito.

[14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Demostración Interactiva](../../css/ejercicios/resueltos/aprendizaje/soluciones/16_bootstrap.html) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_16)

## Diseño ergonómico de formularios con componentes Bootstrap 5 {#ej_17}

Descarga la plantilla de {{< g "formulario" "formulario" >}} HTML sin estilizar y aplícale las clases semánticas de Bootstrap 5 para crear una interfaz limpia y ergonómica:

- Campos de texto, email y contraseña con `form-control` y sus etiquetas correspondientes con `form-label`.
- Agrupaciones de formulario con rejilla `row g-3`.
- Checkboxes y radios con `form-check` e `form-check-input`.
- Selectores estilizados con `form-select`.
- Botones de acción claros con `btn btn-primary`.

Código CSS / Ejemplo: `17_bootstrap_formularios.html`

``` html
<div class="mb-3">
    <label for="emailInput" class="form-label">Correo electrónico</label>
    <input type="email" class="form-control" id="emailInput" placeholder="nombre@ejemplo.com">
</div>
```

> **Nota: Punto clave didáctico**
>
> Las clases de formulario de Bootstrap normalizan el tamaño de fuente, alturas de línea, esquinas redondeadas y el resaltado activo de foco (`focus-ring`) en todos los navegadores.

[17_bootstrap_formularios_html.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/17_bootstrap_formularios_html.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/17_ejercicio_bootstrap_formulario.png) [Ver Solución Comentada](../../ud03-css/practicas/16-ejercicios-resueltos-y-explicados/#ej_17)
