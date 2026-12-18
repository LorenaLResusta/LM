+++
title = "11. Diseño Visual II: Flotantes, Overflow y Border-Image"
weight = 11
aliases = ["/css/archivos/12_flotante.html"]
+++

Históricamente, la propiedad `float` fue el recurso más utilizado para maquetar columnas en la web antes de la llegada de Flexbox y Grid. Comprender el funcionamiento de los flotantes, las soluciones a su colapso (*clearfix*), el control de desbordamiento (`overflow`) y el uso avanzado de `border-image` es fundamental para dominar la arquitectura visual de {{< g "css" "CSS" >}}.

## 1. Elementos Flotantes (`float`) y Limpieza (`clear`)

La propiedad `float` saca a un elemento del flujo normal del documento y lo desplaza a la izquierda (`left`) o a la derecha (`right`), permitiendo que el contenido de texto que le sigue fluya alrededor de él (como en las columnas de una revista).

###### Comportamiento de `float: left | right;`

- El elemento flotante debe tener un ancho (`width`) definido; si no, se encogerá al mínimo de su contenido.
- Los elementos posteriores fluirán abrazando al elemento flotante.
- Los elementos anteriores no se ven afectados en absoluto.

`img.flotante { float: left; margin: 0 1rem 1rem 0; }`

###### La Propiedad `clear: both;`

Indica que un elemento **no permite** flotantes a sus lados. Se fuerza a sí mismo a descender por debajo de cualquier caja flotante adyacente:

`footer { clear: both; /* Se coloca bajo las columnas flotantes */ }`

##### El Problema del Colapso de Altura (*Float Collapse*)

Al flotar todos los elementos dentro de un contenedor padre, el contenedor "no detecta" la altura de sus hijos flotantes y **su altura colapsa a 0 píxeles**, provocando que los fondos y bordes del padre desaparezcan o se monten sobre el contenido siguiente.

![Problema del colapso de flotantes](../../css/imagenes/float_problemas.png)

###### Tres Soluciones para Reparar el Colapso:

1.  **La Solución Moderna (Recomendada):** Añadir al contenedor padre `display: flow-root;`. Crea un nuevo contexto de formato de bloque nativo sin trucos.

2.  **El Clearfix Clásico con Pseudoelemento:**

    ``` css
    .contenedor::after {
        content: "";
        display: table;
        clear: both;
    }
    ```

3.  **Uso de Overflow:** Aplicar al contenedor `overflow: hidden;` (aunque puede recortar sombras o menús desplegables).

> **Consejo de arquitectura moderna:**
>
> En el desarrollo web profesional de hoy en día, `float` solo se usa para colocar imágenes dentro de párrafos de texto. Para maquetar páginas enteras en columnas o rejillas, se utilizan **CSS Flexbox** o **CSS Grid** (o el sistema Grid de {{< g "bootstrap" "Bootstrap" >}}).

## 2. Control de Desbordamiento: La Propiedad `overflow`

Cuando el contenido interior de una caja excede las dimensiones de ancho o alto asignadas, la propiedad `overflow` decide cómo se gestiona el excedente:

###### Visible (Por defecto)

El contenido sobresale visualmente por fuera de los límites de la caja sin cortarse.

###### Oculto / Recortado

Todo lo que supere las dimensiones de la caja queda recortado de forma invisible.

###### Scroll Automático

El navegador muestra barras de scroll únicamente si el contenido excede el espacio disponible.

###### Scroll Permanente

Fuerza a mostrar siempre las barras de desplazamiento, incluso si el contenido cabe holgadamente.

## 3. Bordes Gráficos Avanzados: `border-image`

La propiedad `border-image` permite utilizar un archivo gráfico externo para dibujar un marco decorativo complejo. El navegador divide la imagen en una cuadrícula de **9 regiones** (4 esquinas, 4 lados y 1 centro):

![Corte en 9 regiones con border-image-slice](../../css/imagenes/border-image_regiones_slice.png) División en 9 regiones de corte

###### Subpropiedades de `border-image`:

- **`border-image-source`:** Ruta a la imagen (`url('marco.png')`).
- **`border-image-slice`:** Coordenadas de corte hacia el interior (generalmente en píxeles o porcentajes). Separa las 4 esquinas de los 4 bordes.
- **`border-image-width`:** Grosor visual del borde en pantalla.
- **`border-image-repeat`:** Determina cómo se rellenan los lados: `stretch` (estira la imagen), `repeat` (repite en mosaico) o `round` (repite y escala proporcionalmente).
- **`border-image-outset`:** Distancia por la cual el borde gráfico se dibuja hacia afuera de los límites de la caja.

``` css
.caja-pergamino {
    border: 20px solid transparent;
    border-image: url("../imagenes/borders.png") 30 round;
}
```

## Actividades Prácticas Relacionadas

###### Ejercicio CSS 9

Maquetación en tres columnas flotantes con anchos porcentuales y limpieza de flujo.

[Resolver Ejercicio 9](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_09)

###### Ejercicio CSS 10

Construcción de un esquema completo de sitio web utilizando técnicas de layout.

[Resolver Ejercicio 10](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_10)
