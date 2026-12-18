+++
title = "6. Imágenes en la Web"
weight = 6
aliases = ["/html/archivos/06_multimedia.html"]
+++

## 06. Imágenes en la Web

Inserción con `<img>`, formatos web modernos (JPEG, PNG, WebP, SVG, AVIF), accesibilidad con `alt`, optimización con `loading="lazy"`, `<figure>`, `<picture>` y mapas de imágenes.

[Índice HTML](../../ud02-html/) [Ejercicios](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/)

### 1. Inserción básica: La etiqueta \<img\>

La {{< g "etiqueta" "etiqueta" >}} `<img>` permite incrustar recursos gráficos en una página web. Es un **elemento vacío** (*void element*) que **no tiene etiqueta de cierre** (no existe `</img>`).

En el modelo de maquetación HTML, se clasifica tradicionalmente como un **elemento de reemplazo en línea** (*inline replaced element*): fluye en el texto como una palabra, pero sus dimensiones intrínsecas (ancho y alto) determinan su caja visual.

###### Sintaxis moderna recomendada en HTML5:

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

### 2. La regla de oro del atributo `alt` (Accesibilidad WCAG)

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

### 3. Formatos de imagen en la Web actual

Elegir el formato adecuado es vital para optimizar el peso de la página y garantizar tiempos de carga rápidos:

| Formato        | Extensión       | Tipo                        | Transparencia   | Uso principal recomendado                                                                                                                                   |
|----------------|-----------------|-----------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| (Estándar Web) | `.webp`         | Raster (Con y sin pérdidas) | Sí              | **Formato estrella actual.** Desarrollado por Google. Reduce entre un 25% y 35% el peso frente a JPEG o PNG con idéntica calidad visual.                    |
| (Vectorial)    | `.svg`          | Vectorial (XML)             | Sí              | **Logotipos, iconos e ilustraciones técnicas.** Al ser vectorial no pierde calidad en ninguna resolución (pantallas retina, 4K) y pesa muy pocos kilobytes. |
|                | `.jpg`, `.jpeg` | Raster (Con pérdidas)       | No              | Fotografías complejas y escenas con miles de colores y degradados suaves.                                                                                   |
|                | `.png`          | Raster (Sin pérdidas)       | Sí (Canal alfa) | Imágenes con transparencias complejas, capturas de pantalla o gráficos que contengan tipografía nítida.                                                     |
|                | `.gif`          | Raster (256 colores)        | 1 color binario | Animaciones sencillas tradicionales. Hoy reemplazado por WebP animado o vídeo MP4/WebM por su ineficiente compresión.                                       |
|                | `.avif`         | Raster (Basado en AV1)      | Sí              | Compresión de última generación, superior a WebP para sitios de alto tráfico con fotos HD.                                                                  |

### 4. Rendimiento y Core Web Vitals: Evitar el salto de contenido (CLS)

##### ¿Por qué indicar siempre `width` y `height`?

Antiguamente, muchas personas utilizaban `width` y `height` de forma errónea para encoger fotografías gigantescas en pantalla (deformando la imagen o malgastando datos móviles).

En el desarrollo web moderno, declarar **los atributos `width` y `height` con el tamaño original o relación de aspecto de la imagen** permite que el navegador calcule el espacio necesario *antes* de que el archivo termine de descargarse.

> **Nota: Adiós al Cumulative Layout Shift (CLS)**
>
> Sin las dimensiones declaradas, el texto de la página se coloca arriba y luego pega un "salto brusco" hacia abajo cuando la imagen aparece de golpe, estropeando la experiencia del usuario.

###### Práctica recomendada (HTML + CSS)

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

###### Carga diferida con `loading="lazy"`

El atributo `loading="lazy"` indica al navegador que no descargue la imagen de inmediato si se encuentra fuera de la pantalla inicial (*below the fold*). Se descargará únicamente cuando el usuario se desplace hacia ella.

**Excepción:** No utilices `loading="lazy"` en la imagen principal o cabecera que el usuario ve nada más abrir la página (*hero image* o LCP), ya que en ese caso retrasaría innecesariamente la primera pintura de la web.

### 5. Imágenes como hipervínculos

Para convertir una imagen en un enlace interactivo, se introduce la etiqueta `<img>` dentro de las etiquetas `<a>` y `</a>`:

``` html
<a href="https://www.iessanvicente.com" target="_blank" rel="noopener noreferrer">
    <img src="imagenes/logo_instituto.png" 
         alt="Ir al portal del IES San Vicente" 
         width="200" 
         height="60">
</a>
```

> **Nota: Accesibilidad en imágenes-enlace**
>
> Dado que el enlace no tiene texto visible, el contenido del atributo `alt` de la imagen se convierte en el *nombre accesible* del enlace. Debe describir la acción o destino (p. ej. *"Ir al portal del IES San Vicente"* en lugar de simplemente *"logotipo"*).

##### Ejercicio 5: Inserción de imágenes

Inserción de imágenes con diferentes rutas, formatos y dimensiones en un documento HTML.

[Ver enunciado del Ejercicio 5](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_05)

##### Ejercicio 6: Imágenes con enlace

Transformación de imágenes en {{< g "hipervinculo" "hipervínculos" >}} que redirigen a sitios externos.

[Ver enunciado del Ejercicio 6](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_06)

### 6. Semántica HTML5: \<figure\> y \<figcaption\>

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

### 7. Imágenes adaptativas con \<picture\>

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

### 8. Mapas de imágenes (\<map\> y \<area\>)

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

###### Ejemplo completo de mapa de imagen rectangular:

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

> **Atención: Consideración profesional contemporánea**
>
> Los mapas de imágenes tradicionales con `<map>` y coordenadas fijas en píxeles fueron concebidos para pantallas de escritorio estáticas. En el diseño web {{< g "responsive" "responsive" >}} moderno, al encogerse una imagen para adaptarse a una pantalla móvil, las coordenadas fijas dejan de encajar con el gráfico. Por ello, en proyectos actuales se suelen utilizar **gráficos vectoriales interactivos SVG** o capas CSS posicionadas en porcentaje.

##### Ejercicio 6_2

Creación de un mapa con 4 regiones rectangulares vinculadas a diferentes archivos HTML.

[Ver Ejercicio 6_2](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_06_2)

##### Ejercicio 6_3

Incorporación de cuadros de ayuda emergentes con el atributo `title` en cada región.

[Ver Ejercicio 6_3](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_06_3)

##### Ejercicio 6_4

Definición de regiones irregulares complejas utilizando formas poligonales (`poly`).

[Ver Ejercicio 6_4](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_06_4)
