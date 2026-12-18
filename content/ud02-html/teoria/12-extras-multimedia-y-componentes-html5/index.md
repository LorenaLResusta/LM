+++
title = "12. Extras: Multimedia y Componentes HTML5"
weight = 12
aliases = ["/html/archivos/12_extras.html"]
+++

## 12. Extras: Multimedia Nativa y Componentes HTML5

Vídeo (`<video>`) y audio (`<audio>`) nativos sin plugins, subtítulos con `<track>`, favicons modernos, PDFs con `<object>`, redirecciones y nuevos elementos interactivos (`<details>`, `<dialog>`, `<progress>`).

[Índice HTML](../../ud02-html/) [Ejercicios](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/)

### 1. Multimedia Nativa en HTML5: \<video\> y \<audio\>

> **Nota: El fin de Adobe Flash y los plugins propietarios**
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

###### Sintaxis recomendada con fuentes múltiples y subtítulos:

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

###### Reproductor nativo en vivo:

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

### 2. Incrustación de Documentos y PDFs (\<object\>)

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

Visualizador no disponible. [Abrir PDF](../../html/archivos/14_guia_html.pdf).

##### Ejercicio 25: Proyecto multimedia integrado

Creación de una página temática integrando vídeo local, pista de audio y un documento PDF embebido.

[Ver Ejercicio 25](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_25)

### 3. Metadatos del encabezado: Favicon y Redirección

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

![Ejemplo de icono en la barra de pestañas del navegador](../../html/imagenes/icono_barra.png)

Figura 1. Visualización del icono corporativo en la pestaña del explorador.

###### Ejercicio 23: Incorporación de Favicon

Asignación de un icono personalizado en la cabecera para identificar la pestaña web.

[Ver Ejercicio 23](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_23)

##### B. Redirección automática con `<meta http-equiv="refresh">`

Permite indicar al navegador que espere un determinado número de segundos y cargue automáticamente una nueva página web:

``` html
<!-- Redirige a la web del instituto transcurridos 10 segundos -->
<meta http-equiv="refresh" content="10;url=https://www.iessanvicente.com">
```

> **Atención: Recomendación WCAG de Accesibilidad**
>
> Los lectores de pantalla y usuarios con dificultades de lectura pueden desorientarse si la página salta de golpe. Si se usa una redirección por metaetiqueta, siempre se debe conceder un tiempo prudencial (al menos 10 segundos) e incluir un enlace visible manual en el texto de la página por si la redirección falla.

###### Ejercicio 24: Redirección automática con temporizador

Página informativa con aviso visual que se redirige automáticamente al portal escolar a los 10 segundos.

[Ver Ejercicio 24](../../ud02-html/practicas/14-ejercicios-de-aprendizaje/#ej_24)

### 4. Nuevos Componentes Interactivos Nativos en HTML5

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
