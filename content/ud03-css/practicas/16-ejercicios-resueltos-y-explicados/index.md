+++
title = "16. Ejercicios Resueltos y Explicados"
weight = 16
aliases = ["/css/archivos/17_ejercicios_r.html"]
+++

{{< repasa "ud03-css/teoria/03-reglas-y-selectores-en-css" "ud03-css/teoria/04-criterios-de-seleccion-y-combinadores" "ud03-css/teoria/05-herencia-cascada-y-especificidad-en-css" "ud03-css/teoria/07-tipografia-y-estilos-de-texto-en-css" "ud03-css/teoria/10-diseno-visual-i-modelo-de-cajas-y-posicion" "ud03-css/teoria/11-diseno-visual-ii-flotantes-overflow-y-border-image" "ud03-css/teoria/12-maquetacion-de-paginas-web-homepages" "ud03-css/teoria/13-diseno-web-adaptativo-y-responsive" >}}

Solucionario completo con explicaciones pedagógicas, bloques de código listos para inspeccionar y enlaces directos a los archivos HTML y {{< g "css" "CSS" >}} resueltos.

[Ver Enunciados](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/)

## Estilos en línea (Atributo style) {#ej_01}

Partiendo del documento HTML base, aplica un estilo CSS al primer párrafo utilizando el método de estilo en línea mediante el atributo `style`. El formato consistirá en asignar color verde y un tamaño de fuente de 15 puntos.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/01.html)

``` html
<!-- En el archivo ejercicio1.html -->
<p style="color: green; font-size: 15pt;">
    En un lugar de la Mancha, de cuyo nombre no quiero acordarme...
</p>
<p>
    No ha mucho tiempo que vivía un hidalgo de los de lanza en astillero...
</p>
```

**Explicación:** El atributo `style="..."` añade estilos directamente al elemento sin necesidad de reglas ni {{< g "selector" "selectores" >}}, con la máxima {{< g "especificidad" "especificidad" >}} (1,0,0,0) frente a hojas externas o internas. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_01) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/01.png)

## Hoja de estilo interna (\<style\> en \<head\>) {#ej_02}

Manteniendo el estilo en línea del ejercicio 1 en el primer párrafo, añade una hoja de estilo interna en la cabecera `<head>` que asigne a todos los párrafos (`p`) color rojo y tamaño de fuente de 8 puntos.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/02.html)

``` html
<head>
    <meta charset="UTF-8">
    <title>Ejercicio 2</title>
    <style>
        p {
            color: red;
            font-size: 8pt;
        }
    </style>
</head>
<body>
    <p style="color: green; font-size: 15pt;">Primer párrafo (prevalece style en línea)</p>
    <p>Segundo párrafo (aplica estilo de la hoja interna)</p>
</body>
```

**Explicación:** La regla de tipo `p` tiene especificidad (0,0,0,1), por lo que es superada por el estilo en línea (1,0,0,0) del primer párrafo. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_02) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/02.png)

## Hoja de estilo externa y orden de cascada {#ej_03}

Crea un archivo externo llamado `estilos.css` con reglas para los párrafos (color azul, sangría de 2em y alineación derecha). Guarda una copia del ejercicio anterior como `ejercicio3.html` y vincula la hoja externa. Comprueba qué ocurre al enlazar la hoja externa antes o después de la hoja interna.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/03.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/03.css)

``` css
/* Archivo 03.css */
p { 
    color: blue;
    text-indent: 2em;
    text-align: right;
}

<!-- En 03.html: Si cargamos externa antes de style -->
<link rel="stylesheet" href="03.css">
<style>
    p { color: red; font-size: 8pt; }
</style>
<!-- Prevalece color: red porque la etiqueta <style> va después -->
```

**Explicación:** El algoritmo de cascada resuelve conflictos de igual especificidad priorizando la última declaración en el orden de origen. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_03) [Externa primero, interna después](../../css/ejercicios/resueltos/aprendizaje/resultado/03.png) [Interna primero, externa después](../../css/ejercicios/resueltos/aprendizaje/resultado/03_2.png)

## Selector de Identificador (#id) {#ej_04}

Partiendo de `codigo_html_base.html`, aplica un estilo CSS al cuarto párrafo utilizando un identificador (`id="p4"`). El estilo debe asignar color verde y un tamaño de letra de 15 puntos. Almacena las reglas en una hoja externa `ejercicio4.css` enlazada a `ejercicio4.html`.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/04.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/04.css)

``` css
/* Archivo ejercicio4.css */
#p4 {
    color: green; 
    font-size: 15pt;   
}

<!-- En ejercicio4.html -->
<p id="p4">Este es el cuarto párrafo con id="p4"...</p>
```

**Explicación:** Un selector de ID tiene un peso de especificidad elevado (0,1,0,0), superando a cualquier selector de clase o {{< g "etiqueta" "etiqueta" >}}. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_04) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/04.png)

## Selector de Clase y Selección de Elementos Impares {#ej_05}

Partiendo de `codigo_html_base.html`, aplica un estilo a los párrafos impares del documento. El estilo asignará color azul y tamaño de fuente de 7 puntos. Puedes resolverlo mediante una clase (`class="impar"`) o utilizando la pseudoclase estructural `:nth-child(odd)` en una hoja externa `ejercicio5.css`.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/05.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/05.css)

``` css
/* Archivo 05.css */
p:nth-child(odd) {
    color: blue; 
    font-size: 7pt;    
}

/* O mediante clases HTML: */
.impar {
    color: blue;
    font-size: 7pt;
}
```

**Explicación:** El selector de clase tiene especificidad (0,0,1,0), idéntica a la pseudoclase `:nth-child()`. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_05) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/05.png)

## Pseudoclases de Enlace (:link, :visited, :hover, :active) {#ej_06}

Aplica estilos en `ejercicio6.css` a todos los {{< g "hipervinculo" "hipervínculos" >}} del documento base siguiendo la regla mnemotécnica LVHA: enlaces no visitados en rojo (`red`), visitados en verde (`green`), al situar el ratón encima en azul (`blue`) y en el instante de hacer clic en amarillo (`yellow`).

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/06.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/06.css)

``` css
/* Archivo 06.css */
a:link    { color: red; }    /* Enlace no visitado */
a:visited { color: green; }  /* Enlace ya visitado */
a:hover   { color: blue; }   /* Cursor encima del enlace */
a:active  { color: yellow; } /* Al seleccionar/hacer clic */
a:focus   { color: brown; }  /* Navegación por teclado */
```

**Explicación:** Añadir `:focus` garantiza accesibilidad para usuarios que navegan mediante tabulación de teclado. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_06) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/06.png)

## Pseudoelemento ::first-letter (Letra Capital) {#ej_07}

Aplica estilos en `ejercicio7.css` para crear letras capitulares tipográficas: la primera letra de cada párrafo debe tener un tamaño de 18 puntos, y la primera letra de cada encabezado `<h3>` debe tener un tamaño de 22 puntos.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/07.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/07.css)

``` css
/* Archivo 07.css */
h3::first-letter { 
    font-size: 22pt;
}
p::first-letter {
    font-size: 18pt;
}
```

**Explicación:** Las propiedades aplicables a `::first-letter` están acotadas a tipografía, color, fondos, márgenes y flotación (como `float: left` para letras capitulares encajadas). [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_07) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/07.png)

## Herencia y forzado con inherit {#ej_08}

Aplica al elemento `body` letra de color rojo y un borde sólido de 3px en `ejercicio8.css`. Observa que los párrafos heredan el color pero no el borde. A continuación, añade la regla `border: inherit;` a los párrafos para forzar la herencia del borde.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/08.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/08.css)

``` css
/* Archivo 08.css */
body {
    color: red;
    border-style: solid;
    border-width: 3px;
    border-color: red;
}
p {
    border: inherit;
}
```

**Explicación:** El valor `inherit` computa el valor de la propiedad del padre directo y lo aplica al elemento hijo. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_08) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/08.png)

## Maquetación clásica con flotantes (float y clear) {#ej_09}

Guarda el HTML base como `ejercicio9.html` agrupando el contenido en dos capas contenedoras (`#capa1` y `#capa2`). Elabora cuatro hojas externas (`ejercicio9a.css` a `9d.css`) comprobando las combinaciones de flotación: 9a (Capa 1 flotando a la derecha), 9b (Capa 1 flotando a la izquierda), 9c (Ambas capas flotando a izquierda y derecha), y 9d (Capa 1 a la izquierda y Capa 2 con `clear: both`).

Solución Implementada: [09a (HTML)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09a.html) [09a (CSS)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09a.css) [09b (HTML)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09b.html) [09b (CSS)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09b.css) [09c (HTML)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09c.html) [09c (CSS)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09c.css) [09d (HTML)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09d.html) [09d (CSS)](../../css/ejercicios/resueltos/aprendizaje/soluciones/09d.css)

``` css
/* 09c.css: Columnas enfrentadas */
#capa1 { float: left; width: 48%; background-color: yellow; }
#capa2 { float: right; width: 48%; background-color: grey; }

/* 09d.css: Segunda capa despejando flotación */
#capa1 { float: left; width: 50%; background-color: yellow; }
#capa2 { clear: both; background-color: grey; }
```

**Explicación:** Los elementos con `float` salen del flujo normal del documento. Las cajas no flotadas adyacentes fluyen alrededor de su caja límite. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_09) [codigo_html_base.html](../../css/archivos/codigo_html_base.html) [Resultado 09a](../../css/ejercicios/resueltos/aprendizaje/resultado/09a.png) [Resultado 09b](../../css/ejercicios/resueltos/aprendizaje/resultado/09b.png) [Resultado 09c](../../css/ejercicios/resueltos/aprendizaje/resultado/09c.png) [Resultado 09d](../../css/ejercicios/resueltos/aprendizaje/resultado/09d.png)

## Análisis de esquema web con float y clear {#ej_10}

Analiza la arquitectura clásica de un sitio web con cabecera, dos columnas adyacentes y pie de página. Responde a las tres preguntas técnicas en un documento `ejercicio10.txt`:

1.  ¿Cuántas capas se emplean en el HTML, cuáles son sus nombres y si usan clases o identificadores?
2.  ¿Qué tipo de hoja de estilos se emplea y qué ventajas ofrece para pruebas?
3.  ¿Qué mecanismo CSS permite que las columnas se coloquen lado a lado y qué propiedad evita que el pie de página se solape?

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/10.html) [Versión moderna (HTML)](../../css/ejercicios/resueltos/aprendizaje/soluciones/10_nuevo.html)

``` css
/* Respuestas modelo para ejercicio10.txt */
1. Se utilizan 4 capas principales: header, nav, section y footer, identificadas habitualmente por clases (.header, .nav, .section, .footer) o IDs (#header, #nav...).
2. Se suele usar hoja interna para ejemplos autocontenidos didácticos, aunque en producción es preferible externa por mantenibilidad.
3. Se colocan una junto a otra con float: left (con anchos complementarios, ej. 25% y 75%), y el pie de página utiliza clear: both para no solaparse.
```

**Explicación:** Hoy en día, este patrón se resuelve con Flexbox o CSS Grid sin necesidad de `clear: both` ni desbordamientos. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_10) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/10.png)

## Maquetación estructurada: Portal 'El Rincón del Pirata' {#ej_11}

Construye una página web completa estructurada en contenedores semánticos (cabecera, menú lateral, zona de contenido principal y pie de página). Aplica fondos de color, tipografía estilizada, bordes redondeados y posiciona adecuadamente la imagen temática facilitada.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/11.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/11.css)

``` css
/* Extracto de 11.css */
body {
    background-color: #d1e0e0;
    font-family: Arial, sans-serif;
}
#contenedor {
    width: 900px;
    margin: 20px auto;
    background: #fff;
    border: 1px solid #79a6d2;
    border-radius: 8px;
    overflow: hidden;
}
#menu { float: left; width: 220px; padding: 15px; }
#contenido { margin-left: 250px; padding: 20px; }
```

**Explicación:** El aislamiento de columnas mediante margen compensado o flotación asegura que el contenido no invada la zona de la barra lateral. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_11) [Imagen pirata.png](../../css/ejercicios/resueltos/aprendizaje/soluciones/img/pirata.png) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/11.png)

## Portal integrador de ejercicios con barra de navegación {#ej_12}

Crea una página de índice o portal integrador que reúna y enlace todos los ejercicios realizados en la unidad. La interfaz debe incluir una cabecera con imágenes decorativas (`logo.png` y `img_tree.png`), un menú de navegación estilizado a partir de listas `<ul>` y una zona de bienvenida.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/12.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/12.css)

``` css
/* Menú de navegación en 12.css */
ul.menu {
    list-style-type: none;
    margin: 0;
    padding: 0;
    background-color: #333;
}
ul.menu li a {
    display: block;
    color: white;
    padding: 12px 16px;
    text-decoration: none;
}
ul.menu li a:hover {
    background-color: #111;
}
```

**Explicación:** Convertir los hipervínculos en elementos de bloque expande su área clicable ergonómica a todo el ancho del contenedor. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_12) [Imágenes: logo.png e img_tree.png](../../css/ejercicios/resueltos/aprendizaje/soluciones/img/logo.png) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/12.png)

## Diseño web adaptativo con Media Queries {#ej_13}

Partiendo de la plantilla HTML proporcionada, implementa una hoja de estilo adaptativa con reglas `@media` que restructure el layout según el ancho del dispositivo: disposición a una sola columna en pantallas móviles estrechas y dos columnas en pantallas de escritorio medianas y grandes.

Solución Implementada: [Solución HTML](../../css/ejercicios/resueltos/aprendizaje/soluciones/13_adaptativo.html) [Solución CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/13_adaptativo.css)

``` css
/* Extracto de 13_adaptativo.css */
@media screen and (max-width: 600px) {
    .columna {
        width: 100%;
        float: none;
    }
}
@media screen and (min-width: 601px) {
    .lateral { width: 30%; float: left; }
    .principal { width: 70%; float: left; }
}
```

**Explicación:** Siempre debe incluirse el meta tag `<meta name="viewport" content="width=device-width, initial-scale=1.0">` para que el navegador móvil no aplique zoom de escritorio automático. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_13) [13_adaptativo_html.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/13_adaptativo_html.html) [Resultado en diferentes viewports](../../css/ejercicios/resueltos/aprendizaje/resultado/13.png)

## Reorganización de cajas con Media Queries y CSS Grid {#ej_14}

Utilizando las cuatro cajas del documento base proporcionado, elabora una hoja de estilo con Media Queries o CSS Grid que configure tres disposiciones visuales según la anchura de la ventana:

- **Móvil (\< 600px):** 1 columna apilada verticalmente.
- **Tablet (600px - 992px):** Rejilla 2x2 equilibrada.
- **Escritorio (\> 992px):** Las cuatro cajas alineadas en horizontal o en distribución asimétrica.

Solución Implementada: [Solución completa HTML+CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html)

``` css
/* 14_media_queries_grid.html */
@media screen and (min-width: 600px) and (max-width: 900px) {
    .caja { width: 48%; float: left; margin: 1%; }
}
@media screen and (min-width: 901px) {
    .caja { width: 23%; float: left; margin: 1%; }
}
```

**Explicación:** Modernizado con CSS Grid: `grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));` logra el mismo resultado de forma 100% fluida. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_14) [14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Especificación y Resultado PDF](../../css/ejercicios/resueltos/aprendizaje/resultado/14_media_queries_grid.pdf)

## Distribución flexible con Flexbox (flex-grow y flex-wrap) {#ej_15}

Con el mismo documento base de 4 cajas, implementa un contenedor Flexbox (`display: flex; flex-wrap: wrap;`) que satisfaga estas condiciones:

- Las dos cajas centrales ocupan el doble de tamaño que las laterales (proporción `flex-grow: 2` frente a `flex-grow: 1`).
- Cajas laterales con fondo gris y centrales amarillo-anaranjado.
- Anchura mínima de 200px para las laterales y 300px para las centrales (`flex-basis` o `min-width`) para forzar su redistribución fluida en pantallas pequeñas.

Solución Implementada: [Solución completa HTML+CSS](../../css/ejercicios/resueltos/aprendizaje/soluciones/15_flexbox.html)

``` css
/* 15_flexbox.html */
.flex-container {
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
}
.lateral {
    flex: 1 1 200px;
    background-color: #e0e0e0;
}
.central {
    flex: 2 1 300px;
    background-color: #ffd166;
}
```

**Explicación:** La notación abreviada `flex: [grow] [shrink] [basis]` condensa los tres factores de dimensionamiento flexible en una sola declaración. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_15) [14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Especificación y Resultado PDF](../../css/ejercicios/resueltos/aprendizaje/resultado/15_flexbox.pdf)

## Maquetación adaptativa con el sistema de rejilla de Bootstrap 5 {#ej_16}

Partiendo del documento de 4 cajas, elimina los estilos manuales de posición y aplica las clases de rejilla de 12 columnas de {{< g "bootstrap" "Bootstrap" >}} 5 (`container`, `row`, `col-*`) cumpliendo:

- En pantallas grandes (`lg` o superior ≥ 992px): las 4 cajas en una sola fila (3 columnas cada una: `col-lg-3`).
- En pantallas medianas (`sm` y `md` ≥ 576px): las cajas agrupadas de 2 en 2 (6 columnas cada una: `col-sm-6`).
- En pantallas móviles (\< 576px): cada caja ocupa el ancho completo (`col-12`).
- Separación uniforme con gutters (`g-3`).

Solución Implementada: [Solución interactiva Bootstrap](../../css/ejercicios/resueltos/aprendizaje/soluciones/16_bootstrap.html)

``` html
<!-- Solución con Bootstrap 5.3 -->
<div class="container my-4">
    <div class="row g-3">
        <div class="col-12 col-sm-6 col-lg-3">
            <div class="p-4 bg-info-subtle border rounded shadow-sm text-center">Caja 1</div>
        </div>
        <div class="col-12 col-sm-6 col-lg-3">
            <div class="p-4 bg-warning-subtle border rounded shadow-sm text-center">Caja 2</div>
        </div>
        <div class="col-12 col-sm-6 col-lg-3">
            <div class="p-4 bg-success-subtle border rounded shadow-sm text-center">Caja 3</div>
        </div>
        <div class="col-12 col-sm-6 col-lg-3">
            <div class="p-4 bg-danger-subtle border rounded shadow-sm text-center">Caja 4</div>
        </div>
    </div>
</div>
```

**Explicación:** Con Bootstrap no es necesario escribir Media Queries manuales para orquestar la disposición en columnas entre dispositivos. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_16) [14_media_queries_grid.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/14_media_queries_grid.html) [Demostración Interactiva](../../css/ejercicios/resueltos/aprendizaje/soluciones/16_bootstrap.html)

## Diseño ergonómico de formularios con componentes Bootstrap 5 {#ej_17}

Descarga la plantilla de {{< g "formulario" "formulario" >}} HTML sin estilizar y aplícale las clases semánticas de Bootstrap 5 para crear una interfaz limpia y ergonómica:

- Campos de texto, email y contraseña con `form-control` y sus etiquetas correspondientes con `form-label`.
- Agrupaciones de formulario con rejilla `row g-3`.
- Checkboxes y radios con `form-check` e `form-check-input`.
- Selectores estilizados con `form-select`.
- Botones de acción claros con `btn btn-primary`.

Solución Implementada: [Solución interactiva formulario](../../css/ejercicios/resueltos/aprendizaje/soluciones/17_bootstrap_formularios.html)

``` html
<!-- Formulario estilizado con Bootstrap 5 -->
<form class="row g-3">
    <div class="col-md-6">
        <label for="inputEmail" class="form-label">Email</label>
        <input type="email" class="form-control" id="inputEmail">
    </div>
    <div class="col-md-6">
        <label for="inputPassword" class="form-label">Contraseña</label>
        <input type="password" class="form-control" id="inputPassword">
    </div>
    <div class="col-12">
        <div class="form-check">
            <input class="form-check-input" type="checkbox" id="gridCheck">
            <label class="form-check-label" for="gridCheck">Acepto los términos</label>
        </div>
    </div>
    <div class="col-12">
        <button type="submit" class="btn btn-primary px-4 shadow-sm">Registrarse</button>
    </div>
</form>
```

**Explicación:** El uso de `form-label` y `for="..."` enlazado al `id="..."` del control garantiza máxima accesibilidad (a11y) y una amplia zona táctil en pantallas móviles. [Enunciado](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_17) [17_bootstrap_formularios_html.html](../../css/ejercicios/resueltos/aprendizaje/soluciones/17_bootstrap_formularios_html.html) [Resultado esperado](../../css/ejercicios/resueltos/aprendizaje/resultado/17_ejercicio_bootstrap_formulario.png)
