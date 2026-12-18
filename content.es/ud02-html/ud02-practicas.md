---
title: "UD2 · Prácticas"
weight: 2
bookToc: true
aliases: ["/html/archivos/16_ejercicios.html", "/html/archivos/16_ejercicios_resueltos.html"]
---

# UD2 · HTML

Boletines de ejercicios y sus soluciones. Cada página indica qué apartados de teoría repasar.

## 14. Ejercicios de aprendizaje {#p-14}

{{< repasa "ud02-html/ud02-teoria#t-02" "ud02-html/ud02-teoria#t-03" "ud02-html/ud02-teoria#t-04" "ud02-html/ud02-teoria#t-05" "ud02-html/ud02-teoria#t-07" "ud02-html/ud02-teoria#t-08" "ud02-html/ud02-teoria#t-10" "ud02-html/ud02-teoria#t-11" >}}

### 15. Ejercicios de aprendizaje

Colección de 25 ejercicios prácticos guiados para afianzar todos los conceptos de {{< g "html5" "HTML5" >}} semántico.

##### Saltar directamente a un bloque temático: {#indice-ejercicios}

ejercicio1.html

Realiza una página web cuya apariencia sea similar a la que aparece en el documento de muestra. Aplica encabezados, saltos de línea y párrafos semánticos.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_1.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio1.html) ejercicio2.html

Realiza una página web aplicando formatos de texto semánticos (negrita, cursiva, subrayado, subíndices, superíndices) conforme al modelo propuesto.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_2.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio2.html) ejercicio3.html

Crea una página web con {{< g "hipervinculo" "hipervínculos" >}} a páginas externas y rutas relativas siguiendo el diseño indicado en el documento.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_3.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio3.html) ejercicio4.html

Realiza una página extensa con enlaces internos que salten a diferentes secciones dentro del mismo documento utilizando marcadores (atributos id).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_4.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio4.html) ejercicio5.html

Realiza una página web con tres párrafos e inserta la imagen de muestra descargable en tres posiciones distintas: al principio del primer párrafo, al final del segundo, y como bloque independiente entre el segundo y el tercero.

[Descargar imagen de muestra (imagen_marenostrum.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/imagen_marenostrum.jpg) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio5.html) ejercicio6.html

A partir del Ejercicio 5, transforma las imágenes en hipervínculos interactivos que al hacer clic abran la página web del IES San Vicente.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio5.html) ejercicio6_2.html

A partir de la imagen de 4 colores, crea 4 archivos HTML (amarillo.html, verde.html, rojo.html, azul.html) y define un mapa con 4 áreas rectangulares (shape='rect') que apunten a cada archivo.

``` html
<img src="mapa.png" usemap="#mapa1" alt="mapa 4 colores">
<map name="mapa1">
  <area href="amarillo.html" alt="AMARILLO" shape="rect" coords="0,0,190,190">
  <area href="verde.html" alt="VERDE" shape="rect" coords="210,0,400,190">
  <area href="azul.html" alt="AZUL" shape="rect" coords="0,210,190,400">
  <area href="rojo.html" alt="ROJO" shape="rect" coords="210,210,400,400">
</map>
```

[Descargar imagen de 4 colores (Ej6_2_colores.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/Ej6_2_colores.jpg) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_2/index.html) ejercicio6_3.html

Modifica el ejercicio anterior incorporando el atributo title en cada región del mapa para que aparezca un cuadro de ayuda emergente al pasar el cursor sobre cada color.

``` html
<area href="amarillo.html" title="Región Amarilla" alt="AMARILLO" shape="rect" coords="0,0,190,190">
```

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_3/index.html) ejercicio6_4.html

Crea un mapa de imagen interactivo sobre la imagen de muestra utilizando diferentes tipos de figuras geométricas (rect, circle y poly) para vincular cada logotipo a su sitio web oficial.

[Descargar mapa de logotipos (Ej6_3_mapa.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/Ej6_3_mapa.jpg) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_4/index.html) ejercicio7.html

Realiza una página web cuya apariencia sea similar a la que aparece en el PDF modelo, organizando contenidos mediante listas no ordenadas y ordenadas.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_7.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio7.html) ejercicio8.html

Transforma el Ejercicio 7 para que cada elemento de la lista sea un hipervínculo interactivo a una página web distinta.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio8.html) ejercicio9.html

Realiza una página web con listas jerárquicas multinivel respetando la regla sintáctica de anidar cada sublista dentro de un elemento li padre.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_9.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio9.html) ejercicio10.html

Crea una página web con un glosario de términos técnicos estructurado mediante listas de descripción (dl, dt, dd).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_10.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio10.html) ejercicio11.html

Realiza una página web que contenga una tabla con tu horario del curso (10 filas y 6 columnas) conforme a la vista previa del documento de muestra.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_11.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio11.html) ejercicio12.html

Modifica el Ejercicio 11 sustituyendo las celdas correspondientes por celdas de cabecera semánticas (th) para destacar días y tramos horarios.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_12.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio12.html) ejercicio13.html

Modifica el Ejercicio 12 para que la primera columna tenga un ancho específico y las cinco restantes tengan anchos proporcionados mediante colgroup y col.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio13.html) ejercicio14.html

Realiza una página web con una tabla estructurada semánticamente en cabecera (thead), cuerpos de datos (tbody) y pie de resumen (tfoot) según el modelo PDF.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_14.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio14.html) ejercicio15.html

Realiza una tabla que combine varias celdas horizontalmente mediante el atributo colspan respetando el número total de columnas por fila.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_15.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio15.html) ejercicio16.html

Realiza una tabla combinando celdas verticalmente mediante el atributo rowspan omitiendo las celdas absorbidas en las filas inferiores.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_16.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio16.html) ejercicio17.html

Realiza una página web con una tabla avanzada que combine simultáneamente celdas en horizontal (colspan) y vertical (rowspan).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_17.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio17.html) ejercicio18.html

Diseña una tabla tabular de alta complejidad combinando cabeceras agrupadas multinivel, filas de sumatorio y estilos limpios.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_18.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio18.html) ejercicio19.html

Crea una carpeta llamada ejercicio19 y reorganiza los ejercicios del 1 al 10 para que sigan una estructura homogénea de capas: contenedor, cabecera, indice, cuerpo y pie. Valida los archivos en el servicio oficial del {{< g "w3c" "W3C" >}}.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_19.pdf) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio19/ejercicio1.html) ejercicio20.html

Crea el esqueleto base de una página web estructurada en capas y aplica bordes {{< g "css" "CSS" >}} (border: solid 2px black; margin: 5px; padding: 10px) para verificar visualmente la maquetación en cajas.

``` html
<style type="text/css">
div {
    border: solid 2px black;
    margin: 5px;
    padding: 10px;
}
</style>
```

[Ver esquema de capas (capas.png)](https://lorenalresusta.github.io/LM/html/imagenes/capas.png) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio20.html) ejercicio21.html

Crea una página HTML con un {{< g "formulario" "formulario" >}} de selección y matriculación académica conforme a la captura visual propuesta.

[Ver captura modelo (ejercicio_21.png)](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_21.png) [Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio21.html) ejercicio22.html

Crea un formulario completo con campos de texto tipados, límites de tamaño (size y maxlength), casillas checkbox, botones de radio mutuamente excluyentes, select de calificación y botones de acción.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio22.html) ejercicio23.html

A partir del Ejercicio 22, incorpora un icono en la cabecera (link rel='icon') para que se muestre en la pestaña del explorador web.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio23.html) ejercicio24.html

Crea una página con un mensaje informativo y el logotipo escolar que se redirija automáticamente transcurridos 10 segundos al portal web oficial del IES San Vicente.

``` html
<meta http-equiv="refresh" content="10;url=https://www.iessanvicente.com">
```

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio24.html) ejercicio25.html

Diseña una página web temática que integre un reproductor de vídeo nativo HTML5 con controles, una pista de audio y un documento PDF embebido mediante la {{< g "etiqueta" "etiqueta" >}} object.

[Solución](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio25.html)

## 15. Ejercicios de aprendizaje (Resueltos) {#p-15}

{{< repasa "ud02-html/ud02-teoria#t-02" "ud02-html/ud02-teoria#t-03" "ud02-html/ud02-teoria#t-04" "ud02-html/ud02-teoria#t-05" "ud02-html/ud02-teoria#t-07" "ud02-html/ud02-teoria#t-08" "ud02-html/ud02-teoria#t-10" "ud02-html/ud02-teoria#t-11" >}}

### Ejercicios de aprendizaje (Soluciones)

Consulta las soluciones y propuestas de resolución de los 25 ejercicios prácticos del módulo {{< g "html5" "HTML5" >}}.

##### Saltar directamente a un bloque temático: {#indice-ejercicios}

ejercicio1.html

Realiza una página web cuya apariencia sea similar a la que aparece en el documento de muestra. Aplica encabezados, saltos de línea y párrafos semánticos.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_1.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio1.html) ejercicio2.html

Realiza una página web aplicando formatos de texto semánticos (negrita, cursiva, subrayado, subíndices, superíndices) conforme al modelo propuesto.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_2.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio2.html) ejercicio3.html

Crea una página web con {{< g "hipervinculo" "hipervínculos" >}} a páginas externas y rutas relativas siguiendo el diseño indicado en el documento.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_3.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio3.html) ejercicio4.html

Realiza una página extensa con enlaces internos que salten a diferentes secciones dentro del mismo documento utilizando marcadores (atributos id).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_4.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio4.html) ejercicio5.html

Realiza una página web con tres párrafos e inserta la imagen de muestra descargable en tres posiciones distintas: al principio del primer párrafo, al final del segundo, y como bloque independiente entre el segundo y el tercero.

[Descargar imagen de muestra (imagen_marenostrum.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/imagen_marenostrum.jpg) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio5.html) ejercicio6.html

A partir del Ejercicio 5, transforma las imágenes en hipervínculos interactivos que al hacer clic abran la página web del IES San Vicente.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio5.html) ejercicio6_2.html

A partir de la imagen de 4 colores, crea 4 archivos HTML (amarillo.html, verde.html, rojo.html, azul.html) y define un mapa con 4 áreas rectangulares (shape='rect') que apunten a cada archivo.

``` html
<img src="mapa.png" usemap="#mapa1" alt="mapa 4 colores">
<map name="mapa1">
  <area href="amarillo.html" alt="AMARILLO" shape="rect" coords="0,0,190,190">
  <area href="verde.html" alt="VERDE" shape="rect" coords="210,0,400,190">
  <area href="azul.html" alt="AZUL" shape="rect" coords="0,210,190,400">
  <area href="rojo.html" alt="ROJO" shape="rect" coords="210,210,400,400">
</map>
```

[Descargar imagen de 4 colores (Ej6_2_colores.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/Ej6_2_colores.jpg) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_2/index.html) ejercicio6_3.html

Modifica el ejercicio anterior incorporando el atributo title en cada región del mapa para que aparezca un cuadro de ayuda emergente al pasar el cursor sobre cada color.

``` html
<area href="amarillo.html" title="Región Amarilla" alt="AMARILLO" shape="rect" coords="0,0,190,190">
```

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_3/index.html) ejercicio6_4.html

Crea un mapa de imagen interactivo sobre la imagen de muestra utilizando diferentes tipos de figuras geométricas (rect, circle y poly) para vincular cada logotipo a su sitio web oficial.

[Descargar mapa de logotipos (Ej6_3_mapa.jpg)](https://lorenalresusta.github.io/LM/html/imagenes/Ej6_3_mapa.jpg) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio6_4/index.html) ejercicio7.html

Realiza una página web cuya apariencia sea similar a la que aparece en el PDF modelo, organizando contenidos mediante listas no ordenadas y ordenadas.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_7.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio7.html) ejercicio8.html

Transforma el Ejercicio 7 para que cada elemento de la lista sea un hipervínculo interactivo a una página web distinta.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio8.html) ejercicio9.html

Realiza una página web con listas jerárquicas multinivel respetando la regla sintáctica de anidar cada sublista dentro de un elemento li padre.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_9.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio9.html) ejercicio10.html

Crea una página web con un glosario de términos técnicos estructurado mediante listas de descripción (dl, dt, dd).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_10.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio10.html) ejercicio11.html

Realiza una página web que contenga una tabla con tu horario del curso (10 filas y 6 columnas) conforme a la vista previa del documento de muestra.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_11.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio11.html) ejercicio12.html

Modifica el Ejercicio 11 sustituyendo las celdas correspondientes por celdas de cabecera semánticas (th) para destacar días y tramos horarios.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_12.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio12.html) ejercicio13.html

Modifica el Ejercicio 12 para que la primera columna tenga un ancho específico y las cinco restantes tengan anchos proporcionados mediante colgroup y col.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio13.html) ejercicio14.html

Realiza una página web con una tabla estructurada semánticamente en cabecera (thead), cuerpos de datos (tbody) y pie de resumen (tfoot) según el modelo PDF.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_14.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio14.html) ejercicio15.html

Realiza una tabla que combine varias celdas horizontalmente mediante el atributo colspan respetando el número total de columnas por fila.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_15.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio15.html) ejercicio16.html

Realiza una tabla combinando celdas verticalmente mediante el atributo rowspan omitiendo las celdas absorbidas en las filas inferiores.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_16.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio16.html) ejercicio17.html

Realiza una página web con una tabla avanzada que combine simultáneamente celdas en horizontal (colspan) y vertical (rowspan).

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_17.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio17.html) ejercicio18.html

Diseña una tabla tabular de alta complejidad combinando cabeceras agrupadas multinivel, filas de sumatorio y estilos limpios.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_18.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio18.html) ejercicio19.html

Crea una carpeta llamada ejercicio19 y reorganiza los ejercicios del 1 al 10 para que sigan una estructura homogénea de capas: contenedor, cabecera, indice, cuerpo y pie. Valida los archivos en el servicio oficial del {{< g "w3c" "W3C" >}}.

[Ver modelo PDF](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_19.pdf) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio19/ejercicio1.html) ejercicio20.html

Crea el esqueleto base de una página web estructurada en capas y aplica bordes {{< g "css" "CSS" >}} (border: solid 2px black; margin: 5px; padding: 10px) para verificar visualmente la maquetación en cajas.

``` html
<style type="text/css">
div {
    border: solid 2px black;
    margin: 5px;
    padding: 10px;
}
</style>
```

[Ver esquema de capas (capas.png)](https://lorenalresusta.github.io/LM/html/imagenes/capas.png) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio20.html) ejercicio21.html

Crea una página HTML con un {{< g "formulario" "formulario" >}} de selección y matriculación académica conforme a la captura visual propuesta.

[Ver captura modelo (ejercicio_21.png)](https://lorenalresusta.github.io/LM/html/ejercicios/ejercicio_21.png) [Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio21.html) ejercicio22.html

Crea un formulario completo con campos de texto tipados, límites de tamaño (size y maxlength), casillas checkbox, botones de radio mutuamente excluyentes, select de calificación y botones de acción.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio22.html) ejercicio23.html

A partir del Ejercicio 22, incorpora un icono en la cabecera (link rel='icon') para que se muestre en la pestaña del explorador web.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio23.html) ejercicio24.html

Crea una página con un mensaje informativo y el logotipo escolar que se redirija automáticamente transcurridos 10 segundos al portal web oficial del IES San Vicente.

``` html
<meta http-equiv="refresh" content="10;url=https://www.iessanvicente.com">
```

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio24.html) ejercicio25.html

Diseña una página web temática que integre un reproductor de vídeo nativo HTML5 con controles, una pista de audio y un documento PDF embebido mediante la {{< g "etiqueta" "etiqueta" >}} object.

[Ver Solución Completa](https://lorenalresusta.github.io/LM/html/ejercicios/resueltos/ejercicio25.html)
