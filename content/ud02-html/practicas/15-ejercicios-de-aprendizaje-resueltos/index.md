+++
title = "15. Ejercicios de aprendizaje (Resueltos)"
weight = 15
aliases = ["/html/archivos/16_ejercicios_resueltos.html"]
+++

{{< repasa "ud02-html/teoria/02-etiquetas-basicas-y-estructura-minima" "ud02-html/teoria/03-estructura-del-texto-y-flujo-de-documento" "ud02-html/teoria/04-formato-del-texto-y-semantica-en-linea" "ud02-html/teoria/05-hipervinculos-y-navegacion-web" "ud02-html/teoria/07-listas-en-html5" "ud02-html/teoria/08-tablas-en-html5" "ud02-html/teoria/10-agrupacion-capas-y-semantica-html5" "ud02-html/teoria/11-formularios-en-html5" >}}

## Ejercicios de aprendizaje (Soluciones)

Consulta las soluciones y propuestas de resolución de los 25 ejercicios prácticos del módulo {{< g "html5" "HTML5" >}}.

[Índice HTML](../../ud02-html/) [Ver Enunciados](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/)

###### Saltar directamente a un bloque temático: {#indice-ejercicios}

ejercicio1.html

Realiza una página web cuya apariencia sea similar a la que aparece en el documento de muestra. Aplica encabezados, saltos de línea y párrafos semánticos.

[Ver modelo PDF](../../html/ejercicios/ejercicio_1.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio1.html) ejercicio2.html

Realiza una página web aplicando formatos de texto semánticos (negrita, cursiva, subrayado, subíndices, superíndices) conforme al modelo propuesto.

[Ver modelo PDF](../../html/ejercicios/ejercicio_2.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio2.html) ejercicio3.html

Crea una página web con {{< g "hipervinculo" "hipervínculos" >}} a páginas externas y rutas relativas siguiendo el diseño indicado en el documento.

[Ver modelo PDF](../../html/ejercicios/ejercicio_3.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio3.html) ejercicio4.html

Realiza una página extensa con enlaces internos que salten a diferentes secciones dentro del mismo documento utilizando marcadores (atributos id).

[Ver modelo PDF](../../html/ejercicios/ejercicio_4.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio4.html) ejercicio5.html

Realiza una página web con tres párrafos e inserta la imagen de muestra descargable en tres posiciones distintas: al principio del primer párrafo, al final del segundo, y como bloque independiente entre el segundo y el tercero.

[Descargar imagen de muestra (imagen_marenostrum.jpg)](../../html/imagenes/imagen_marenostrum.jpg) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio5.html) ejercicio6.html

A partir del Ejercicio 5, transforma las imágenes en hipervínculos interactivos que al hacer clic abran la página web del IES San Vicente.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio5.html) ejercicio6_2.html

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

[Descargar imagen de 4 colores (Ej6_2_colores.jpg)](../../html/imagenes/Ej6_2_colores.jpg) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio6_2/index.html) ejercicio6_3.html

Modifica el ejercicio anterior incorporando el atributo title en cada región del mapa para que aparezca un cuadro de ayuda emergente al pasar el cursor sobre cada color.

``` html
<area href="amarillo.html" title="Región Amarilla" alt="AMARILLO" shape="rect" coords="0,0,190,190">
```

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio6_3/index.html) ejercicio6_4.html

Crea un mapa de imagen interactivo sobre la imagen de muestra utilizando diferentes tipos de figuras geométricas (rect, circle y poly) para vincular cada logotipo a su sitio web oficial.

[Descargar mapa de logotipos (Ej6_3_mapa.jpg)](../../html/imagenes/Ej6_3_mapa.jpg) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio6_4/index.html) ejercicio7.html

Realiza una página web cuya apariencia sea similar a la que aparece en el PDF modelo, organizando contenidos mediante listas no ordenadas y ordenadas.

[Ver modelo PDF](../../html/ejercicios/ejercicio_7.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio7.html) ejercicio8.html

Transforma el Ejercicio 7 para que cada elemento de la lista sea un hipervínculo interactivo a una página web distinta.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio8.html) ejercicio9.html

Realiza una página web con listas jerárquicas multinivel respetando la regla sintáctica de anidar cada sublista dentro de un elemento li padre.

[Ver modelo PDF](../../html/ejercicios/ejercicio_9.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio9.html) ejercicio10.html

Crea una página web con un glosario de términos técnicos estructurado mediante listas de descripción (dl, dt, dd).

[Ver modelo PDF](../../html/ejercicios/ejercicio_10.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio10.html) ejercicio11.html

Realiza una página web que contenga una tabla con tu horario del curso (10 filas y 6 columnas) conforme a la vista previa del documento de muestra.

[Ver modelo PDF](../../html/ejercicios/ejercicio_11.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio11.html) ejercicio12.html

Modifica el Ejercicio 11 sustituyendo las celdas correspondientes por celdas de cabecera semánticas (th) para destacar días y tramos horarios.

[Ver modelo PDF](../../html/ejercicios/ejercicio_12.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio12.html) ejercicio13.html

Modifica el Ejercicio 12 para que la primera columna tenga un ancho específico y las cinco restantes tengan anchos proporcionados mediante colgroup y col.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio13.html) ejercicio14.html

Realiza una página web con una tabla estructurada semánticamente en cabecera (thead), cuerpos de datos (tbody) y pie de resumen (tfoot) según el modelo PDF.

[Ver modelo PDF](../../html/ejercicios/ejercicio_14.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio14.html) ejercicio15.html

Realiza una tabla que combine varias celdas horizontalmente mediante el atributo colspan respetando el número total de columnas por fila.

[Ver modelo PDF](../../html/ejercicios/ejercicio_15.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio15.html) ejercicio16.html

Realiza una tabla combinando celdas verticalmente mediante el atributo rowspan omitiendo las celdas absorbidas en las filas inferiores.

[Ver modelo PDF](../../html/ejercicios/ejercicio_16.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio16.html) ejercicio17.html

Realiza una página web con una tabla avanzada que combine simultáneamente celdas en horizontal (colspan) y vertical (rowspan).

[Ver modelo PDF](../../html/ejercicios/ejercicio_17.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio17.html) ejercicio18.html

Diseña una tabla tabular de alta complejidad combinando cabeceras agrupadas multinivel, filas de sumatorio y estilos limpios.

[Ver modelo PDF](../../html/ejercicios/ejercicio_18.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio18.html) ejercicio19.html

Crea una carpeta llamada ejercicio19 y reorganiza los ejercicios del 1 al 10 para que sigan una estructura homogénea de capas: contenedor, cabecera, indice, cuerpo y pie. Valida los archivos en el servicio oficial del {{< g "w3c" "W3C" >}}.

[Ver modelo PDF](../../html/ejercicios/ejercicio_19.pdf) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio19/ejercicio1.html) ejercicio20.html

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

[Ver esquema de capas (capas.png)](../../html/imagenes/capas.png) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio20.html) ejercicio21.html

Crea una página HTML con un {{< g "formulario" "formulario" >}} de selección y matriculación académica conforme a la captura visual propuesta.

[Ver captura modelo (ejercicio_21.png)](../../html/ejercicios/ejercicio_21.png) [Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio21.html) ejercicio22.html

Crea un formulario completo con campos de texto tipados, límites de tamaño (size y maxlength), casillas checkbox, botones de radio mutuamente excluyentes, select de calificación y botones de acción.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio22.html) ejercicio23.html

A partir del Ejercicio 22, incorpora un icono en la cabecera (link rel='icon') para que se muestre en la pestaña del explorador web.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio23.html) ejercicio24.html

Crea una página con un mensaje informativo y el logotipo escolar que se redirija automáticamente transcurridos 10 segundos al portal web oficial del IES San Vicente.

``` html
<meta http-equiv="refresh" content="10;url=https://www.iessanvicente.com">
```

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio24.html) ejercicio25.html

Diseña una página web temática que integre un reproductor de vídeo nativo HTML5 con controles, una pista de audio y un documento PDF embebido mediante la {{< g "etiqueta" "etiqueta" >}} object.

[Ver Solución Completa](../../html/ejercicios/resueltos/ejercicio25.html)
