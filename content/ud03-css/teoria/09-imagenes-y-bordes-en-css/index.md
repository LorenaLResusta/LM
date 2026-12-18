+++
title = "9. Imágenes y Bordes en CSS"
weight = 9
aliases = ["/css/archivos/10_Ejemplos_Imagenes_bordes.html"]
+++

El tratamiento de imágenes y el diseño de bordes definen la personalidad visual de una interfaz web. {{< g "css" "CSS" >}} moderno proporciona propiedades de ajuste como `object-fit` y `aspect-ratio`, esquinas redondeadas con `border-radius` y sombras profundas mediante `box-shadow` sin recurrir a trucos de edición de imagen.

## 1. Bordes, Sombras y Redondeo

###### `border` (Grosor, Estilo, Color)

Bordes sólidos, punteados o discontinuos:

`border: 2px solid #0d6efd;`

###### `border-radius` (Esquinas)

Curvatura de esquinas. Con `50%` crea avatares o círculos perfectos:

`border-radius: 0.5rem; /* o 50% */`

###### `box-shadow` (Elevación)

Sombra para generar profundidad visual y sensación de elevación:

`box-shadow: 0 4px 6px rgba(0,0,0,0.1);`

## 2. Ajuste Profesional de Imágenes en CSS Moderno

###### `object-fit: cover;` — Cero Distorsión

Al fijar un ancho y alto a una imagen, esta suele achatarse o deformarse. Con `object-fit: cover;`, la imagen conserva su proporción de aspecto rellenando el contenedor y recortando los sobrantes suavemente (igual que `background-size: cover`).

``` css
.avatar {
    width: 80px;
    height: 80px;
    object-fit: cover;
    border-radius: 50%;
}
```

###### `aspect-ratio: 16 / 9;` — Estabilidad CLS

Propiedad moderna estándar de CSS que reserva el espacio exacto de la imagen antes de que se descargue, evitando saltos bruscos en el contenido de la página (*Cumulative Layout Shift*).

``` css
.miniatura-video {
    width: 100%;
    aspect-ratio: 16 / 9;
    object-fit: cover;
}
```

## 3. Visor Interactivo de Ejemplos

Selecciona uno de los 9 ejemplos de maquetación y formateo de imágenes para inspeccionar su código y comportamiento:

1\. Tamaño y Bordes Código Fuente

Resultado Renderizado

Utilidades de Imágenes en {{< g "bootstrap" "Bootstrap" >}} 5.3 Aprende a usar clases nativas como `.img-fluid`, `.rounded`, `.rounded-circle` y `.shadow`. [Ver Bootstrap Media](../../ud03-css/teoria/14-frameworks-de-diseno-bootstrap-5-3/)
