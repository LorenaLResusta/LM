+++
title = "8. Tablas en HTML5"
weight = 8
aliases = ["/html/archivos/08_tablas.html"]
+++

## 08. Tablas en HTML5

Estructura semántica con `<table>`, `<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, encabezados accesibles con `scope`, combinación de celdas (`colspan` y `rowspan`) y diseño responsivo.

[Índice HTML](../../ud02-html/) [Ejercicios](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/)

> **Cuidado: Regla de Oro: Las tablas son SOLO para Datos Tabulares**
>
> En los primeros años de la web (HTML 3.2 y HTML 4), se abusaba de tablas invisibles para colocar columnas, menús y maquetar la interfaz gráfica de los sitios web. **En el desarrollo web moderno, esto es una mala práctica severa.** La maquetación estructural debe realizarse exclusivamente con {{< g "css" "CSS" >}} (Grid y Flexbox). El elemento `<table>` debe reservarse únicamente para información estructurada en filas y columnas bidimensionales (horarios, calendarios, tablas de precios, estadísticas, inventarios).

### 1. Estructura básica: \<table\>, \<tr\>, \<td\> y \<caption\>

Una tabla HTML se organiza de forma bidimensional fila por fila mediante los siguientes elementos estructurales:

- `<table>`: Elemento raíz contenedor que engloba toda la tabla.
- `<caption>`: **Título accesible de la tabla.** Debe ser obligatoriamente el *primer hijo inmediato* dentro de `<table>`. Describe brevemente el contenido de la tabla a lectores de pantalla y usuarios visuales.
- `<tr>` (*table row*): Representa cada fila horizontal de la tabla.
- `<td>` (*table data*): Representa cada celda individual que contiene un dato.

###### Código HTML estándar:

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

###### Previsualización en el navegador:

|       |             |              |
|-------|-------------|--------------|
| Lunes | Martes      | Miércoles    |
| LMSGI | Bases Datos | Programación |

Horario lectivo matinal - 1º DAW

###### Atributos visuales obsoletos en HTML5:

Atributos como `border="..."`, `cellspacing="..."`, `cellpadding="..."`, `width="..."`, `height="..."`, `align="..."`, `valign="..."` y `bgcolor="..."` están **totalmente obsoletos** en la especificación {{< g "html5" "HTML5" >}}. Todos los márgenes, rellenos, alineaciones y colores deben aplicarse mediante CSS nativo o con las clases de utilidad de {{< g "bootstrap" "Bootstrap" >}} 5 (como `.table`, `.table-hover`, `.text-center`, `.align-middle`).

##### Ejercicio 11: Horario de clase con tabla básica

Creación de una página web con una tabla que represente el horario semanal del ciclo formativo (10 filas y 6 columnas).

[Ver Ejercicio 11](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_11)

### 2. Celdas de cabecera (\<th\>) y el atributo scope

Las celdas que contienen títulos o encabezados descriptivos no deben ser `<td>`, sino **`<th>`** (*table header*). Por defecto, los navegadores las muestran en negrita y centradas, pero su verdadero valor es **semántico y de accesibilidad**.

##### El atributo `scope` (Accesibilidad WCAG):

Para que los programas lectores de pantalla para personas invidentes sepan a qué datos corresponde cada cabecera mientras navegan celda por celda, debemos indicar la dirección con el atributo `scope`:

| Valor de `scope` | Significado y Comportamiento                                                                    |
|------------------|-------------------------------------------------------------------------------------------------|
| `scope="col"`    | Indica que el `<th>` es la cabecera de todas las celdas de la **columna** situada debajo de él. |
| `scope="row"`    | Indica que el `<th>` es la cabecera de todas las celdas de la **fila** situada a su derecha.    |

###### Ejemplo accesible con `scope`:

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

###### Previsualización:

| Código | Acrónimo | Nombre Completo           |
|--------|----------|---------------------------|
| 01     | HTML     | HyperText Markup Language |
| 02     | CSS      | Cascading Style Sheets    |

Lenguajes de programación web

##### Ejercicio 12: Celdas destacadas y encabezados

Modificación del horario escolar introduciendo celdas de cabecera semánticas en días y franjas horarias.

[Ver Ejercicio 12](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_12)

### 3. Grupos semánticos: \<thead\>, \<tbody\> y \<tfoot\>

Las tablas complejas deben dividirse en secciones semánticas claramente diferenciadas:

- `<thead>` (Cabecera): Agrupa las filas con los títulos de las columnas. Si una tabla larga se imprime en varias páginas, el navegador repetirá automáticamente el `thead` al inicio de cada hoja.
- `<tbody>` (Cuerpo de datos): Contiene las filas con los registros de datos principales. Una tabla puede tener varios `<tbody>` consecutivos si se desea dividir el contenido en diferentes bloques temáticos.
- `<tfoot>` (Pie de tabla): Contiene filas de resumen, totales, promedios o notas al pie de la tabla.

###### Ejemplo completo de factura con \<thead\>, \<tbody\> y \<tfoot\>:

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

![Estructura de thead, tbody y tfoot en tablas HTML](../../html/imagenes/tablas.png)

Figura 1. Esquema organizativo de filas agrupadas por cabecera, cuerpo y pie.

##### Ejercicio 14: Cabecera, cuerpos y pie de tabla

Maquetación de tablas organizadas en múltiples bloques de datos utilizando `thead`, `tbody` y `tfoot`.

[Ver Ejercicio 14](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_14)

### 4. Grupos de columnas (\<colgroup\> y \<col\>)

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

[Ver Ejercicio 13](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_13)

### 5. Fusión de celdas: colspan y rowspan

Para combinar celdas contiguas se utilizan los atributos **`colspan`** y **`rowspan`** dentro de una etiqueta `<td>` o `<th>`:

`colspan="n"` (Combinar Columnas)

Hace que una celda se expanda **horizontalmente** abarcando *n* columnas contiguas a su derecha.

> **Atención: ¡Importante!**
>
> Las celdas absorbidas por la fusión deben **eliminarse del código HTML** de esa misma fila para que no se descuadre la tabla.

`rowspan="n"` (Combinar Filas)

Hace que una celda se expanda **verticalmente** abarcando *n* filas contiguas hacia abajo.

> **Atención: ¡Importante!**
>
> En las filas siguientes situadas debajo, debes **omitir la celda** ocupada por el `rowspan` para evitar desbordar el número de columnas.

###### Código con celdas combinadas:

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

###### Previsualización del resultado:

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

###### Ejercicio 15

Combinación de columnas horizontales con `colspan`.

[Ver Ej. 15](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_15)

###### Ejercicio 16

Combinación de filas verticales con `rowspan`.

[Ver Ej. 16](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_16)

###### Ejercicio 17

Tabla compleja combinando simultáneamente filas y columnas.

[Ver Ej. 17](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_17)

###### Ejercicio 18

Reto final de maquetación avanzada de datos tabulares.

[Ver Ej. 18](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_18)

### 6. Tablas responsivas en dispositivos móviles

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
