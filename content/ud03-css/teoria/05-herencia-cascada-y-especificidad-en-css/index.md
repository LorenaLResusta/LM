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

**`inherit`** Fuerza al elemento a tomar el mismo valor que tenga su contenedor padre directo (incluso en propiedades no heredables como `border: inherit;`). **`initial`** Restablece la propiedad al valor por defecto fijado en la especificación oficial de la {{< g "w3c" "W3C" >}}. **`unset`** Si la propiedad es heredable actúa como `inherit`; en caso contrario, actúa como `initial`. **Ejercicio CSS 8:** Herencia en el Cuerpo del Documento Aplica estilos al elemento `<body>` y comprueba cómo se propagan a los párrafos y enlaces internos. [Resolver Ejercicio 8](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_08)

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

{{< animacion titulo="Cuando dos reglas chocan: gana la más específica" alto="290" >}}
nodos:
  - {id: el, x: 320, y: 32, t: "<p id=\"aviso\" class=\"nota\">Hola</p>", forma: etiqueta, w: 420, h: 28, c: 1}
  - {id: r1, x: 110, y: 120, t: "p", sub: "color: azul · 0-0-1", w: 170, h: 56, c: 1}
  - {id: r2, x: 320, y: 120, t: ".nota", sub: "color: verde · 0-1-0", w: 170, h: 56, c: 2}
  - {id: r3, x: 530, y: 120, t: "#aviso", sub: "color: rojo · 1-0-0", w: 170, h: 56, c: 6}
  - {id: res, x: 320, y: 215, t: "Hola", forma: etiqueta, w: 160, h: 44, c: 1}
  - {id: msg, x: 320, y: 268, t: "", forma: etiqueta, w: 600, h: 28, c: 3}
flechas:
  - {id: f1, de: r1, a: res}
  - {id: f2, de: r2, a: res}
  - {id: f3, de: r3, a: res}
pasos:
  - texto: "Este párrafo tiene un `id` y una `class`. Tres reglas CSS lo afectan a la vez y **cada una le da un color distinto**."
    mostrar: [el, r1, r2, r3]
  - texto: "Primero se aplica la regla de **etiqueta** `p`. Especificidad **0-0-1** (id-clase-etiqueta): es la más débil."
    mostrar: [res, f1]
    cambiar: {msg: "De momento el texto es azul"}
    resaltar: [r1]
  - texto: "La regla de **clase** `.nota` (0-1-0) pesa más que cualquier etiqueta, así que **gana** y el texto pasa a verde."
    mostrar: [f2, msg]
    cambiar: {msg: "Ahora es verde: una clase vale más que una etiqueta"}
    resaltar: [r2]
  - texto: "La regla de **id** `#aviso` (1-0-0) pesa más que cualquier número de clases. Gana el **rojo**."
    mostrar: [f3]
    cambiar: {msg: "Resultado final: rojo. Un id vale más que una clase"}
    resaltar: [r3, res]
  - texto: "Si dos reglas tuviesen **igual especificidad**, ganaría la que aparece **más tarde** en la hoja de estilos (la cascada). `!important` rompe todo esto: úsalo solo como último recurso."
    resaltar: [msg]
{{< /animacion >}}
