+++
title = "10. Diseño Visual I: Modelo de Cajas y Posición"
weight = 10
aliases = ["/css/archivos/11_visual.html"]
+++

En el motor de renderizado de cualquier navegador web, **absolutamente todo elemento HTML es una caja rectangular**. El Modelo de Cajas (*Box Model*) y los esquemas de posicionamiento constituyen las reglas fundamentales que determinan las dimensiones y la ubicación de cada elemento en la pantalla.

## 1. El Modelo de Cajas (*Box Model*)

Cada caja de {{< g "css" "CSS" >}} está formada concéntricamente por cuatro áreas diferenciadas, desde el interior hacia el exterior:

![Esquema del Modelo de Cajas: Content, Padding, Border, Margin](../../css/imagenes/modelo_cajas.png)

###### Contenido (Content)

El núcleo donde se renderiza el texto, imagen, video u otros elementos hijos. Dimensionado por `width` y `height`.

###### Relleno (Padding)

Espacio libre interior transparente entre el contenido y el borde. Hereda el color o imagen de fondo del elemento.

###### Borde (Border)

Línea que delimita el padding del exterior. Puede ser visible o transparente, con estilos sólidos, punteados o redondeados.

###### Margen (Margin)

Espacio exterior que separa la caja de las cajas vecinas. Siempre es transparente y permite el centrado automático (`margin: 0 auto;`).

##### La propiedad `box-sizing: border-box;`

En el modelo tradicional de CSS (`content-box`), si un elemento medía `width: 300px` y se le añadía `padding: 20px` y `border: 5px`, el ancho total en pantalla se convertía en **350px** (300 + 40 + 10), provocando desbordamientos de página y descuadres en cuadrículas.

Con **`box-sizing: border-box;`**, el `padding` y el `border` se restan hacia dentro del ancho especificado. Si pides 300px, medirá **exactamente 300px**.

``` css
*, *::before, *::after {
    box-sizing: border-box;
}
```

## 2. Tipos de Visualización: La Propiedad `display`

###### Bloque

Ocupa todo el ancho disponible del contenedor padre. Empieza en una nueva línea y respeta `width`, `height`, `margin` y `padding` (ej: `<div>`, `<p>`, `<h1>`).

###### En Línea

Ocupa solo el ancho justo de su contenido. Fluye dentro del texto, no crea saltos de línea y **no** admite `width` ni `height` (ej: `<span>`, `<a>`, `<strong>`).

###### Bloque en Línea

Lo mejor de ambos mundos: se alinea horizontalmente sin salto de línea como un elemento inline, pero acepta dimensiones exactas de `width` y `height` (ej: botones, tarjetas flotantes).

###### Ocultación Total

Elimina completamente el elemento del renderizado de la página: no ocupa espacio visual ni interactivo en el flujo del documento.

## 3. Esquemas de Posicionamiento (`position`)

La propiedad `position` define la mecánica para desplazar o anclar una caja en la pantalla mediante las coordenadas `top`, `bottom`, `left`, `right` y el orden de capas `z-index`:

| Valor      | En el Flujo Normal | Comportamiento y Uso Típico                                                                                                                                                             |
|------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `static`   |                    | Posición natural según el orden HTML. Las propiedades `top`, `left`, etc. y `z-index` no tienen ningún efecto.                                                                          |
| `relative` |                    | Se desplaza respecto a su posición original sin alterar a los elementos vecinos. **Uso esencial:** Servir como contenedor de referencia para hijos con `position: absolute`.            |
| `absolute` |                    | Se posiciona respecto al ancestro posicionado más cercano (que tenga `relative`, `absolute` o `fixed`). El resto de elementos actúan como si no existiera.                              |
| `fixed`    |                    | Anclado directamente a la ventana gráfica del navegador (*viewport*). Permanece siempre visible aunque el usuario haga scroll (ej: barras superiores fijas, botones flotantes de chat). |
| `sticky`   |                    | Actúa como `relative` hasta que el scroll de la página alcanza un umbral definido (ej: `top: 0;`), momento en el cual se "pega" como `fixed` mientras dure su contenedor padre.         |

###### Boceto Estructural y Flujo Visual

Inspecciona el prototipo de estructura básica de cajas dividido en cabecera, navegación lateral y cuerpo principal.

[Abrir Demostración Visual](../../css/archivos/ejemplos/pruebas_visual1.html)
