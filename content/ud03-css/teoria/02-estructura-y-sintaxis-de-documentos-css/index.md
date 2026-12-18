+++
title = "2. Estructura y Sintaxis de Documentos CSS"
weight = 2
aliases = ["/css/archivos/02_estructura.html"]
+++

Un documento o archivo {{< g "css" "CSS" >}} (con extensión `.css`) está compuesto por una secuencia de **reglas de estilo**. Cada regla le indica al motor de renderizado del navegador exactamente *a qué elementos HTML* debe aplicar un conjunto determinado de *propiedades visuales*.

## Anatomía de una Regla CSS

Toda regla en CSS consta de dos partes elementales: el **selector** y el **bloque de declaraciones**.

Esquema general de sintaxis ![Sintaxis de una regla CSS: Selector, Propiedad y Valor](../../css/imagenes/sintaxis.jpg)

###### 1. Selector

Indica los elementos del documento HTML a los que afectará la regla (ej: `h1`, `p`, `.boton`).

###### 2. Propiedad

La característica visual que se desea modificar, seguida siempre de dos puntos `:` (ej: `color`, `font-size`).

###### 3. Valor

El ajuste o medida asignado a la propiedad, finalizado obligatoriamente con punto y coma `;` (ej: `blue`, `1.5rem`).

### Ejemplo Práctico en un Archivo `estilos.css`

Archivo: estilos.css

``` css
/* 1. Regla para el cuerpo del documento */
body {
    background-color: #f8f9fa;
    font-family: system-ui, -apple-system, sans-serif;
    color: #212529;
    line-height: 1.6;
}

/* 2. Regla para los párrafos generales */
p {
    margin-bottom: 1rem;
    text-align: justify;
}

/* 3. Regla para encabezados destacados */
h1, h2, h3 {
    color: #0d6efd;
    font-weight: 700;
}
```

## Comentarios en CSS

Los comentarios permiten documentar el código, organizar secciones o desactivar reglas temporalmente sin que el navegador las ejecute:

``` css
/* Comentario de una sola línea */

/* ========================================================
   SECCIÓN DE NAVEGACIÓN Y CABECERA
   Comentario de bloque para separar módulos o componentes
   ======================================================== */
.navbar {
    position: sticky;
    top: 0;
}
```

> **Atención: ¡Atención con los comentarios!**
>
> En CSS nativo **no existe** el comentario de doble barra (`//`) de {{< g "javascript" "JavaScript" >}} o C++. Usar `//` en un archivo CSS es un error de sintaxis que provocará que el navegador ignore esa regla o la siguiente.

## Unidades de Medida en CSS

Para definir tamaños de fuente, márgenes, rellenos o dimensiones de contenedores, CSS ofrece dos categorías principales de unidades:

###### Unidades Absolutas

Tienen un valor fijo y no cambian según el dispositivo ni la configuración del usuario.

- `px` (Píxeles de pantalla)
- `pt`, `pc` (Puntos tipográficos)
- `cm`, `mm`, `in` (Físicas)

###### Unidades Relativas (Recomendadas)

Se adaptan dinámicamente al tamaño del elemento padre, a la raíz o a la pantalla.

- `rem` (Root EM - Relativo a `<html>`)
- `em` (Relativo al font-size del elemento)
- `%` (Porcentaje respecto al contenedor padre)
- `vw` / `vh` (Porcentaje del viewport)

**Por qué usamos `rem` en desarrollo moderno:** Por defecto en la mayoría de navegadores `1rem = 16px`. Si un usuario con discapacidad visual aumenta el tamaño de fuente base de su navegador a 24px, una interfaz maquetada con `rem` se escala automáticamente de forma proporcional, mientras que con `px` quedaría rígida e inaccesible.

## Variables Nativas en CSS (*Custom Properties*)

El estándar moderno de CSS permite almacenar valores reutilizables (como paletas de colores corporativos o espaciados) utilizando la pseudoclase global `:root` y la función `var()`:

``` css
/* 1. Declaración centralizada en la raíz del documento */
:root {
    --color-primario: #0d6efd;
    --color-secundario: #6c757d;
    --radio-borde: 0.5rem;
}

/* 2. Invocación limpia en cualquier selector */
.tarjeta-destacada {
    border: 2px solid var(--color-primario);
    border-radius: var(--radio-borde);
}

.boton {
    background-color: var(--color-primario);
    color: #ffffff;
}
```

Documentación de referencia {{< g "w3c" "W3C" >}} y MDN Consulta la especificación de propiedades y sintaxis en la red oficial de desarrolladores de Mozilla. [MDN Sintaxis CSS](https://developer.mozilla.org/es/docs/Web/CSS/Syntax)
