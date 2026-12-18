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

{{< animacion titulo="El modelo de cajas, capa a capa" alto="290" >}}
nodos:
  - {id: mar, x: 320, y: 140, t: "", w: 420, h: 230, c: 4}
  - {id: bor, x: 320, y: 140, t: "", w: 340, h: 170, c: 6}
  - {id: pad, x: 320, y: 140, t: "", w: 270, h: 120, c: 5}
  - {id: con, x: 320, y: 140, t: "Contenido", sub: "texto, imagen…", w: 180, h: 62, c: 1}
  - {id: lm, x: 320, y: 36, t: "margin", forma: etiqueta, w: 90, h: 22, c: 4}
  - {id: lb, x: 320, y: 66, t: "border", forma: etiqueta, w: 90, h: 22, c: 6}
  - {id: lp, x: 320, y: 96, t: "padding", forma: etiqueta, w: 90, h: 22, c: 5}
  - {id: msg, x: 320, y: 272, t: "", forma: etiqueta, w: 600, h: 28, c: 3}
pasos:
  - texto: "Para el navegador **todo elemento es una caja rectangular**. En el centro está el **contenido**: el texto o la imagen. Su tamaño lo fijan `width` y `height`."
    mostrar: [con, msg]
    cambiar: {msg: "width y height miden solo el contenido"}
    resaltar: [con]
  - texto: "Alrededor del contenido va el **relleno** (`padding`): espacio vacío **dentro** de la caja, con el color de fondo del elemento."
    mostrar: [pad, lp, con]
    cambiar: {msg: "padding: separa el contenido del borde"}
    resaltar: [pad]
  - texto: "Después viene el **borde** (`border`), la línea visible que rodea el relleno y el contenido."
    mostrar: [bor, lb, pad, lp, con]
    cambiar: {msg: "border: grosor, estilo y color"}
    resaltar: [bor]
  - texto: "Por fuera queda el **margen** (`margin`): espacio **entre** esta caja y las vecinas. Es siempre transparente."
    mostrar: [mar, lm, bor, lb, pad, lp, con]
    cambiar: {msg: "margin: separa esta caja de las demás"}
    resaltar: [mar]
  - texto: "Ojo con las cuentas: ancho total = contenido + padding + borde + margen (a ambos lados). Con `box-sizing: border-box`, `width` incluye relleno y borde."
    cambiar: {msg: "ancho total = contenido + 2·padding + 2·borde + 2·margen"}
    resaltar: [msg]
{{< /animacion >}}
