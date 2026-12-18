+++
title = "5. Herencia, Cascada y Especificidad en CSS"
weight = 5
aliases = ["/css/archivos/06_herencia.html"]
+++

La letra **«C»** de {{< g "css" "CSS" >}} significa *Cascading* (en {{< g "especificidad" "cascada" >}}). Comprender cómo se heredan las propiedades entre elementos padres e hijos y cómo calcula el navegador el peso exacto de cada regla (especificidad) es el conocimiento técnico más determinante para escribir código limpio y predecible.

## 1. El Principio de Herencia (*Inheritance*)

Cuando un elemento padre tiene asignada una propiedad CSS, algunos de sus estilos se transmiten automáticamente a sus descendientes. Sin embargo, no todas las propiedades se comportan igual:

###### Propiedades Heredables (Por defecto)

Afectan principalmente al texto y la tipografía:

- `color`
- `font-family`, `font-size`, `font-weight`
- `line-height`, `letter-spacing`
- `text-align`, `visibility`

###### Propiedades No Heredables

Afectan a la caja física, fondo y disposición espacial:

- `margin`, `padding`
- `border`, `border-radius`
- `background` (color e imágenes)
- `width`, `height`, `display`, `position`

###### Control Explícito de Herencia: Valores Universales

**`inherit`** Fuerza al elemento a tomar el mismo valor que tenga su contenedor padre directo (incluso en propiedades no heredables como `border: inherit;`). **`initial`** Restablece la propiedad al valor por defecto fijado en la especificación oficial de la {{< g "w3c" "W3C" >}}. **`unset`** Si la propiedad es heredable actúa como `inherit`; en caso contrario, actúa como `initial`. **Ejercicio CSS 8:** Herencia en el Cuerpo del Documento Aplica estilos al elemento `<body>` y comprueba cómo se propagan a los párrafos y enlaces internos. [Resolver Ejercicio 8](../../ud03-css/15-boletin-de-ejercicios-practicos/#ej_08)

## 2. Cálculo Riguroso de la Especificidad

Cuando dos o más reglas compiten por dar estilo al mismo elemento, el navegador calcula una puntuación de **especificidad** dividida en cuatro categorías `(A, B, C, D)`:

| Categoría             | Tipo de Selector                                               | Peso | Ejemplo                                             |
|-----------------------|----------------------------------------------------------------|------|-----------------------------------------------------|
| A: En línea           | Atributo `style="..."`                                         |      | `<p style="color: red;">`                           |
| B: Identificadores    | Selector de ID (`#id`)                                         |      | `#menu-principal`                                   |
| C: Clases y Atributos | Clases (`.btn`), Atributos (`[type]`), Pseudoclases (`:hover`) |      | `.nav-link:hover` → (2 clases/estados: 0, 0, 2, 0)  |
| D: Elementos          | Etiquetas HTML (`p`, `div`) y Pseudoelementos (`::before`)     |      | `article p::first-line` → (0, 0, 0, 3)              |
| Sin valor             | Universal (`*`), Combinadores (`>`, `+`, `~`), `:where()`      |      | `div > *` → Aporta solo el peso de div (0, 0, 0, 1) |

###### Ejemplo Práctico de Resolución de Conflictos

``` css
/* Regla 1: 1 etiqueta */
p { color: blue; }                        /* Peso: (0, 0, 0, 1) */

/* Regla 2: 1 etiqueta + 1 clase */
p.grupo { color: green; }                  /* Peso: (0, 0, 1, 1) - ¡Gana a Regla 1! */

/* Regla 3: 1 etiqueta + 1 ID */
p#tercero { color: red; }                  /* Peso: (0, 1, 0, 1) - ¡Gana a Regla 2! */

/* Regla 4: Estilo en línea en HTML */
<p id="tercero" style="color: gray;">      /* Peso: (1, 0, 0, 0) - ¡Gana a todos! */
```

Comprueba la demostración interactiva: [Ver demo de herencia en navegador](../../css/archivos/ejemplo_herencia.html)

## 3. Arquitectura Limpia: `!important` y `@layer`

> **Cuidado: ¡Regla de oro profesional — Evita !important !**
>
> Agregar `!important` al final de una declaración anula por la fuerza el cálculo natural de la especificidad. Aunque parece una solución rápida para sobrescribir estilos rebeldes, rompe el principio de cascada y hace que el mantenimiento a largo plazo sea una pesadilla. En su lugar, aumenta la especificidad del selector o reordena los archivos CSS.

###### La Solución Moderna en CSS3+: Capas de Cascada (`@layer`)

Las capas de cascada permiten estructurar las reglas en niveles lógicos de prioridad independiente (por ejemplo: reseteo, componentes y utilidades). Las reglas de una capa superior siempre vencen a una inferior, sin importar la especificidad interna de sus {{< g "selector" "selectores" >}}:

``` css
/* Definición del orden de prioridad de capas (de menor a mayor) */
@layer base, componentes, utilidades;

@layer componentes {
    .tarjeta {
        background-color: #ffffff;
        padding: 1.5rem;
    }
}

@layer utilidades {
    .bg-dark {
        background-color: #212529; /* Prevalece sin necesidad de !important */
    }
}
```
