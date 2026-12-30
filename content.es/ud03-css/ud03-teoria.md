---
title: "UD3 · Teoría"
weight: 1
bookToc: true
aliases: ["/css/archivos/01_tipos_hojas.html", "/css/archivos/02_estructura.html", "/css/archivos/03_selectores.html", "/css/archivos/04_criterios.html", "/css/archivos/06_herencia.html", "/css/archivos/07_Ejemplos_Background.html", "/css/archivos/08_Ejemplos_Text.html", "/css/archivos/09_Ejemplos_Links_Tablas.html", "/css/archivos/10_Ejemplos_Imagenes_bordes.html", "/css/archivos/11_visual.html", "/css/archivos/12_flotante.html", "/css/archivos/13_Ejemplos_Homepages.html", "/css/archivos/15_disenyo_adaptativo2.html", "/css/archivos/16_bootstrap.html", "/css/index.html"]
---

# UD3 · CSS

Apartados de teoría de la unidad, en orden. Las prácticas de cada apartado están enlazadas al final.

## 1. Tipos de Hojas de Estilo en CSS {#t-01}

El lenguaje **{{< g "css" "CSS" >}}** (*Cascading Style Sheets*) fue diseñado con un principio clave de la arquitectura web: **separar el contenido y la estructura semántica (HTML) de la presentación y el diseño visual (CSS)**. Para aplicar reglas de estilo a un documento web existen tres métodos fundamentales, además de directivas modulares de importación.

> [!NOTE]
> **Principio de separación de responsabilidades**
>
> Mantener el diseño en archivos independientes no solo hace el código más limpio y legible, sino que acelera notablemente la carga de las páginas web gracias a la memoria caché de los navegadores.

### Tres Formas de Insertar CSS

Estilo en línea (*Inline style*)

Se define directamente dentro de la {{< g "etiqueta" "etiqueta" >}} HTML deseada mediante el atributo global `style`. El valor del atributo contiene una o más declaraciones CSS separadas por punto y coma.

``` html
<p style="color: #0d6efd; margin-left: 20px; font-weight: bold;">
    Este párrafo tiene estilos aplicados en línea.
</p>
```

**Ventaja:** Inmediatez para pruebas rápidas y maquetación de correos electrónicos (HTML emails). **Desventaja:** Rompe la separación de código, no es reutilizable y tiene una {{< g "especificidad" "especificidad" >}} muy alta difícil de sobrescribir. Hoja de estilo interna o incrustada (*Embedded*)

Las reglas CSS se escriben dentro del elemento `<style>` ubicado en la cabecera (`<head>`) del documento HTML. Afectan a todos los elementos coincidentes de esa página en particular.

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Página con estilos internos</title>
    <style>
        body {
            background-color: #f8f9fa;
            font-family: system-ui, sans-serif;
        }
        h1 {
            color: #0d6efd;
            border-bottom: 2px solid #dee2e6;
        }
        p {
            line-height: 1.6;
            margin-bottom: 1rem;
        }
    </style>
</head>
```

**Ventaja:** Ideal para estilos únicos de una página o para inyectar CSS crítico (*Critical CSS*) mejorando la velocidad de carga. **Desventaja:** No se comparte entre diferentes páginas del sitio web; cambiar un estilo global requeriría editar archivo por archivo. Hoja de estilo externa (*External stylesheet*) — Estándar recomendado

Es la mejor práctica indiscutible en desarrollo web. El código CSS se redacta en un archivo independiente con extensión `.css` y se vincula a cualquier página HTML mediante la etiqueta `<link>` dentro de `<head>`.

index.html

``` html
<head>
    <meta charset="UTF-8">
    <title>Mi sitio web</title>
    <link rel="stylesheet" href="css/estilos.css">
</head>
```

*En {{< g "html5" "HTML5" >}} el atributo `type="text/css"` es obsoleto y redundante, pues CSS es el estándar por defecto.* css/estilos.css

``` css
body {
    margin: 0;
    font-family: system-ui, sans-serif;
    color: #212529;
}

.boton-principal {
    background-color: #0d6efd;
    color: #ffffff;
    border-radius: 0.375rem;
}
```

**Por qué es el método profesional:** Permite cambiar el aspecto corporativo completo de miles de páginas modificando un único archivo. Además, el navegador web guarda el archivo `.css` en su **memoria caché** tras la primera visita, por lo que las siguientes páginas cargan de forma casi instantánea sin volver a descargar los estilos.

#### La directiva de importación modular: `@import`

CSS permite importar hojas de estilo dentro de otras hojas de estilo mediante la regla `@import`. Debe colocarse obligatoriamente en la primera línea del archivo CSS o al inicio del bloque `<style>`, antes de cualquier otra regla.

``` css
/* En el archivo principal estilos.css */
@import url("reset.css");
@import url("tipografia.css");
@import url("botones.css");

/* Reglas generales posteriores */
main {
    padding: 2rem;
}
```

> **Aviso de rendimiento:**
>
> `@import` carga los archivos de forma *secuencial* (uno tras otro), generando un cuello de botella en la red. En proyectos de producción modernos se prefiere usar múltiples etiquetas `<link>` en HTML (que cargan en paralelo) o herramientas de compilación/empaquetado (como Vite o Webpack).

### Comparativa de Métodos

| Método               | Ubicación                              | Ámbito                       | Aprovecha Caché | Recomendación |
|----------------------|----------------------------------------|------------------------------|-----------------|---------------|
| En línea (*Inline*)  | Atributo `style="..."`                 | Elemento individual          |                 |               |
| Interna (*Embedded*) | Elemento `<style>` en `<head>`         | Una sola página HTML         |                 |               |
| Externa (*Linked*)   | Archivo `.css` + etiqueta `<link>`     | Múltiples páginas del portal |                 |               |
| Regla `@import`      | Primera línea dentro de un archivo CSS | Según el archivo destino     |                 |               |

### Orden de Prioridad en Cascada

¿Qué ocurre si para un mismo elemento (por ejemplo, un `<p>`) se declaran reglas contradictorias en los diferentes tipos de hojas? El navegador resuelve el conflicto evaluando el orden de la **cascada**:

Hoja Externa

Aplica los estilos generales de todo el sitio web. Es la base de diseño corporativo.

Hoja Interna

Sobrescribe a la hoja externa si está declarada después en el `<head>` o tiene {{< g "selector" "selectores" >}} más específicos.

Estilo en Línea

El estilo en línea dentro de la etiqueta HTML sobrescribe tanto a hojas internas como externas para esa propiedad concreta.

> [!NOTE]
> **Regla del orden en el documento**
>
> Entre hojas de estilo externas e internas, en caso de igualdad de especificidad, **la última que aparezca leída en el código HTML prevalecerá sobre las anteriores**. Por este motivo, siempre enlazamos librerías externas como {{< g "bootstrap" "Bootstrap" >}} antes que nuestro propio archivo `estilos.css`.

### Actividades Prácticas Guiadas

Pon a prueba los conceptos aprendidos resolviendo los siguientes ejercicios prácticos de nuestro taller de CSS:

##### Ejercicio CSS 1

Aplicar estilos en línea directamente al primer párrafo de un documento web base.

[Resolver Ejercicio 1](/ud03-css/ud03-practicas/)

##### Ejercicio CSS 2

Incrustar una hoja de estilo interna mediante `<style>` para formatear párrafos y comprobar la cascada.

[Resolver Ejercicio 2](/ud03-css/ud03-practicas/)

##### Ejercicio CSS 3

Crear un archivo externo `estilos.css`, vincularlo con `<link>` y analizar la resolución de conflictos.

[Resolver Ejercicio 3](/ud03-css/ud03-practicas/) Documento HTML base para los ejercicios Plantilla mínima necesaria para realizar las prácticas 1, 2 y 3. [Ver código base](https://lorenalresusta.github.io/LM/css/archivos/codigo_html_base.html)

## 2. Estructura y Sintaxis de Documentos CSS {#t-02}

Un documento o archivo {{< g "css" "CSS" >}} (con extensión `.css`) está compuesto por una secuencia de **reglas de estilo**. Cada regla le indica al motor de renderizado del navegador exactamente *a qué elementos HTML* debe aplicar un conjunto determinado de *propiedades visuales*.

### Anatomía de una Regla CSS

Toda regla en CSS consta de dos partes elementales: el **selector** y el **bloque de declaraciones**.

Esquema general de sintaxis ![Sintaxis de una regla CSS: Selector, Propiedad y Valor](https://lorenalresusta.github.io/LM/css/imagenes/sintaxis.jpg)

##### 1. Selector

Indica los elementos del documento HTML a los que afectará la regla (ej: `h1`, `p`, `.boton`).

##### 2. Propiedad

La característica visual que se desea modificar, seguida siempre de dos puntos `:` (ej: `color`, `font-size`).

##### 3. Valor

El ajuste o medida asignado a la propiedad, finalizado obligatoriamente con punto y coma `;` (ej: `blue`, `1.5rem`).

#### Ejemplo Práctico en un Archivo `estilos.css`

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

### Comentarios en CSS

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

> [!WARNING]
> **¡Atención con los comentarios!**
>
> En CSS nativo **no existe** el comentario de doble barra (`//`) de {{< g "javascript" "JavaScript" >}} o C++. Usar `//` en un archivo CSS es un error de sintaxis que provocará que el navegador ignore esa regla o la siguiente.

### Unidades de Medida en CSS

Para definir tamaños de fuente, márgenes, rellenos o dimensiones de contenedores, CSS ofrece dos categorías principales de unidades:

{{< ilustra id="ud03-unidades" alt="Tres cajas. 200 píxeles mide siempre lo mismo. 50 por ciento mide la mitad de su contenedor. 2 rem mide el doble del tamaño de letra de la página: con letra de 16 píxeles, 32 píxeles." pie="px es fijo; % depende del contenedor; rem depende del tamaño de letra de la página." >}}

##### Unidades Absolutas

Tienen un valor fijo y no cambian según el dispositivo ni la configuración del usuario.

- `px` (Píxeles de pantalla)
- `pt`, `pc` (Puntos tipográficos)
- `cm`, `mm`, `in` (Físicas)

##### Unidades Relativas (Recomendadas)

Se adaptan dinámicamente al tamaño del elemento padre, a la raíz o a la pantalla.

- `rem` (Root EM - Relativo a `<html>`)
- `em` (Relativo al font-size del elemento)
- `%` (Porcentaje respecto al contenedor padre)
- `vw` / `vh` (Porcentaje del viewport)

**Por qué usamos `rem` en desarrollo moderno:** Por defecto en la mayoría de navegadores `1rem = 16px`. Si un usuario con discapacidad visual aumenta el tamaño de fuente base de su navegador a 24px, una interfaz maquetada con `rem` se escala automáticamente de forma proporcional, mientras que con `px` quedaría rígida e inaccesible.

### Variables Nativas en CSS (*Custom Properties*)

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

## 3. Reglas y Selectores en CSS {#t-03}

Los **{{< g "selector" "selectores" >}}** son el mecanismo que permite a {{< g "css" "CSS" >}} buscar y apuntar a los elementos específicos del documento HTML para aplicarles formato. Conocer su sintaxis, tipología y niveles de {{< g "especificidad" "especificidad" >}} es la base indispensable de la maquetación web.

### Selectores Básicos: Tipo, Universal y Agrupación

`p { ... }`

##### Selector de Elemento

Afecta a **todas** las {{< g "etiqueta" "etiquetas" >}} del tipo indicado presentes en el documento HTML (ej: todos los párrafos `<p>`, encabezados `<h1>` o listas).

`* { ... }`

##### Comodín Universal

El asterisco selecciona absolutamente **todos los elementos** del {{< g "dom" "DOM" >}}. Se emplea en reglas de reseteo inicial, como normalizar el {{< g "cajas" "modelo de cajas" >}}.

`h1, h2, p { }`

##### Selectores Múltiples

Separados por comas (`,`). Permite aplicar un mismo bloque de declaraciones a diferentes elementos sin duplicar código CSS (filosofía DRY).

``` css
/* 1. Selector Universal: Reseteo de márgenes y modelo de cajas */
* {
    box-sizing: border-box;
    margin: 0;
}

/* 2. Selector de tipo */
p {
    color: #212529;
    line-height: 1.6;
}

/* 3. Agrupación de selectores */
h1, h2, h3 {
    color: #0d6efd;
    font-family: 'Segoe UI', sans-serif;
}
```

### Selector de Identificador (`#id`)

En HTML, el atributo `id` asigna un **nombre único** a un elemento concreto. En CSS se apunta a él anteponiendo el símbolo almohadilla (`#`).

``` html
<header id="cabecera-principal">
    <h1>Portal Educativo</h1>
</header>
```

``` css
#cabecera-principal {
    background-color: #212529;
    padding: 1.5rem;
}
```

> [!NOTE]
> **Buena práctica profesional**
>
> Un `id` debe ser único en todo el documento. Debido a que los identificadores tienen una *especificidad muy alta* en la cascada, en maquetación moderna se recomienda usar **clases** para estilizar y reservar los `id` para enlaces ancla (fragmentos URL) y {{< g "javascript" "JavaScript" >}}.

**Ejercicio CSS 4:** Identificadores Aplica estilos selectivos a elementos HTML mediante identificadores únicos `#id`. [Resolver Ejercicio 4](/ud03-css/ud03-practicas/)

### Selector de Clase (`.class`)

El atributo `class` es la herramienta fundamental del diseño modular: permite agrupar varios elementos bajo un mismo estilo y un solo elemento puede tener múltiples clases separadas por espacios. En CSS se referencia con un punto (`.`).

``` html
<!-- Un elemento puede tener múltiples clases -->
<button class="btn btn-primario redondeado">
    Aceptar
</button>
```

``` css
.btn {
    padding: 0.5rem 1rem;
}
.btn-primario {
    background-color: #0d6efd;
    color: white;
}
.redondeado {
    border-radius: 0.375rem;
}
```

**Ejercicio CSS 5:** Clases de Estilo Aplica formato a elementos agrupados mediante clases simples y compuestas. [Resolver Ejercicio 5](/ud03-css/ud03-practicas/)

### Pseudoclases (*Pseudo-classes*)

Una pseudoclase (sintaxis `:nombre` con **un solo dos puntos**) clasifica a un elemento según su estado dinámico frente al usuario o su posición en la estructura:

``` css
/* Estados de un enlace (Regla nemotécnica LVHA) */
a:link    { color: #0d6efd; }  /* Enlace sin visitar */
a:visited { color: #6f42c1; }  /* Enlace ya visitado en el historial */
a:hover   { color: #dc3545; }  /* Cursor encima del enlace */
a:active  { color: #fd7e14; }  /* En el instante de hacer clic */

/* Foco en inputs y accesibilidad */
input:focus {
    border-color: #0d6efd;
    outline: none;
}

/* Posición estructural */
li:first-child { font-weight: bold; }
li:last-child  { border-bottom: none; }
```

> [!NOTE]
> **Regla mnemotécnica del orden de enlaces (LVHA)**
>
> Para que los estilos respondan correctamente en todos los navegadores, las pseudoclases deben escribirse en este orden exacto: **L**ink → **V**isited → **H**over → **A**ctive (fácil de recordar como *«**L**o**V**e **HA**te»*).

**Ejercicio CSS 6:** Estados con Pseudoclases Estiliza enlaces interactivos controlando sus estados `:link`, `:hover` y elementos hijos con `:first-child`. [Resolver Ejercicio 6](/ud03-css/ud03-practicas/)

### Pseudoelementos (*Pseudo-elements*)

Un pseudoelemento permite dar estilo a una parte específica del elemento o generar contenido decorativo virtual sin agregarlo al código HTML. En la especificación moderna de CSS3 se escriben con **doble dos puntos** (`::`) para distinguirlos de las pseudoclases:

##### `::before` y `::after`

Inserta contenido decorativo virtual antes o después del contenido del elemento. Requiere obligatoriamente la propiedad `content`:

``` css
.nota::before {
    content: "📌 ";
}
.enlace-ext::after {
    content: " ↗";
}
```

##### `::first-letter` y `::first-line`

Estiliza tipográficamente la letra inicial (letra capitular) o la primera línea de un párrafo:

``` css
p::first-letter {
    font-size: 2.5rem;
    font-weight: bold;
    float: left;
}
p::first-line {
    font-variant: small-caps;
}
```

**Ejercicio CSS 7:** Pseudoelementos Tipográficos Crea efectos de letra capitular con `::first-letter` e inserción de contenido dinámico con `::before`. [Resolver Ejercicio 7](/ud03-css/ud03-practicas/)

### Guía Resumen de Selectores Básicos

| Patrón de Selector         | Ejemplo           | Descripción de Selección                                            |
|----------------------------|-------------------|---------------------------------------------------------------------|
| Universal                  | `*`               | Selecciona absolutamente todos los elementos del documento.         |
| Tipo / Etiqueta            | `p`, `h1`, `div`  | Selecciona todas las etiquetas coincidentes en la página.           |
| Identificador              | `#cabecera`       | Selecciona el único elemento con el atributo `id="cabecera"`.       |
| Clase                      | `.alerta`         | Selecciona todos los elementos con la clase `class="alerta"`.       |
| Combinado Etiqueta.Clase   | `p.destacado`     | Selecciona solo los párrafos que contengan la clase `destacado`.    |
| Pseudoclase de Enlace      | `a:hover`         | Selecciona los enlaces cuando el cursor del ratón pasa sobre ellos. |
| Pseudoclase Estructural    | `li:first-child`  | Selecciona el primer elemento hijo dentro de su lista contenedora.  |
| Pseudoelemento Virtual     | `p::before`       | Inserta un elemento virtual al comienzo del párrafo con `content`.  |
| Pseudoelemento Tipográfico | `p::first-letter` | Aplica formato a la primera letra del texto del párrafo.            |

## 4. Criterios de Selección y Combinadores {#t-04}

En proyectos web reales, dar estilo a una página requiere apuntar a elementos basándose en **cómo se relacionan en el árbol del {{< g "dom" "DOM" >}}** (padres, hijos, hermanos) o en los **valores de sus atributos HTML**. Los combinadores y {{< g "selector" "selectores" >}} avanzados proporcionan esta precisión quirúrgica.

### 1. Combinadores de Relación Jerárquica

Un combinador une dos selectores simples para definir una relación espacial o jerárquica entre ellos:

Descendiente (Espacio) `A B { ... }`

Selecciona **todos los elementos B** que se encuentren dentro de A, sin importar el nivel de anidamiento o profundidad.

``` css
/* Cualquier <p> dentro de <article> */
article p {
    line-height: 1.7;
}
```

Hijo Directo (`>`) `A > B { ... }`

Selecciona solo los elementos B que sean **hijos inmediatos** de A. Si hay una {{< g "etiqueta" "etiqueta" >}} intermedia, no se aplica.

``` css
/* Solo los <li> hijos directos de <ul> */
ul > li {
    list-style-type: square;
}
```

Hermano Adyacente (`+`) `A + B { ... }`

Selecciona el elemento B que aparece **inmediatamente después** de A, compartiendo el mismo elemento padre.

``` css
/* El primer párrafo que sigue a un <h2> */
h2 + p {
    font-size: 1.2rem;
    color: #495057;
}
```

Hermano General (`~`) `A ~ B { ... }`

Selecciona **todos los hermanos B** que se encuentren después de A al mismo nivel jerárquico, aunque no sean contiguos.

``` css
/* Todos los <p> que van tras un <h2> */
h2 ~ p {
    margin-bottom: 1.5rem;
}
```

{{< ilustra id="ud03-combinadores" alt="El mismo árbol dos veces: article contiene dos párrafos y una section, y la section contiene otro párrafo. article p selecciona los tres párrafos. article > p selecciona solo los dos que son hijos directos." pie="El espacio llega a cualquier nivel; el signo > solo a los hijos directos." >}}

### 2. Pseudoclases Estructurales de Posición: `:nth-child()`

La pseudoclase `:nth-child(fórmula)` permite seleccionar elementos según su posición matemática exacta entre sus hermanos.

``` css
/* 1. Palabras clave: odd (impar: 1, 3, 5...) y even (par: 2, 4, 6...) */
tbody tr:nth-child(odd)  { background-color: #f8f9fa; } /* Cebrado de tablas */
tbody tr:nth-child(even) { background-color: #ffffff; }

/* 2. Ciclos periódicos: cada 3 elementos */
li:nth-child(3n) { border-bottom: 2px solid #0d6efd; }

/* 3. Primer y último elemento */
li:first-child { font-weight: bold; }
li:last-child  { color: #dc3545; }
```

{{< ilustra id="ud03-nth-child" alt="Seis elementos numerados. nth-child(odd) marca el 1, el 3 y el 5; nth-child(3n) marca el 3 y el 6; first-child marca el 1." pie="Qué elementos de la lista marca cada selector." >}}

> [!NOTE]
> **Diferencia entre :nth-child() y :nth-of-type()**
>
> `:nth-child(2)` selecciona el elemento si es el *segundo hijo en total* de su padre (sin importar la etiqueta). En cambio, `p:nth-of-type(2)` busca específicamente el *segundo párrafo*, ignorando encabezados o imágenes intermedias.

### 3. Selectores de Atributos HTML

Permiten aplicar estilos a elementos en función de la existencia o del valor específico de sus atributos (como `href`, `type`, `target`, `src`):

| Selector          | Ejemplo               | Significado / Caso de Uso                                                     |
|-------------------|-----------------------|-------------------------------------------------------------------------------|
| `[attr]`          | `a[target]`           | Tiene el atributo presente, sin importar su valor.                            |
| `[attr="valor"]`  | `input[type="email"]` | Coincidencia exacta con el valor indicado.                                    |
| `[attr^="valor"]` | `a[href^="https://"]` | El valor **comienza** por esa cadena (ej: enlaces seguros HTTPS).             |
| `[attr$="valor"]` | `a[href$=".pdf"]`     | El valor **termina** en esa extensión (ej: colocar icono a descargas PDF).    |
| `[attr*="valor"]` | `a[href*="google"]`   | El valor **contiene** la subcadena en cualquier posición.                     |
| `[attr~="valor"]` | `[class~="activo"]`   | El atributo contiene una lista separada por espacios donde figura la palabra. |
| `[attr|="valor"]` | `[lang|="es"]`        | Comienza por el valor seguido de un guion (ej: `es-ES`, `es-MX`).             |

#### Ejemplo Práctico en Formularios y Enlaces

``` css
/* 1. Estilo para enlaces que abren en nueva pestaña */
a[target="_blank"]::after {
    content: " ↗";
    font-size: 0.85em;
}

/* 2. Añadir icono automático a enlaces de descarga PDF */
a[href$=".pdf"]::before {
    content: "📄 ";
}

/* 3. Inputs obligatorios resaltados en formularios */
input[required] {
    border-left: 4px solid #dc3545;
}
```

### 4. Selectores Lógicos Modernos: `:not()` e `:is()`

##### Negación con `:not(selector)`

Selecciona todos los elementos que **no** cumplan la condición indicada:

``` css
/* Todos los botones excepto el primario */
button:not(.btn-primary) {
    opacity: 0.8;
}
```

##### Agrupación con `:is()`

Simplifica selectores largos y repetitivos en una sola línea legible:

``` css
/* Encabezados dentro de cabecera o artículo */
:is(header, article) h1 {
    color: #0d6efd;
}
```

Taller Práctico de {{< g "css" "CSS" >}} Pon en práctica combinadores y selectores de atributos en el boletín interactivo de ejercicios. [Ir a los Ejercicios](/ud03-css/ud03-practicas/#p-15)

## 5. Herencia, Cascada y Especificidad en CSS {#t-05}

La letra **«C»** de {{< g "css" "CSS" >}} significa *Cascading* (en {{< g "especificidad" "cascada" >}}). Comprender cómo se heredan las propiedades entre elementos padres e hijos y cómo calcula el navegador el peso exacto de cada regla (especificidad) es el conocimiento técnico más determinante para escribir código limpio y predecible.

### 1. El Principio de Herencia (*Inheritance*)

Cuando un elemento padre tiene asignada una propiedad CSS, algunos de sus estilos se transmiten automáticamente a sus descendientes. Sin embargo, no todas las propiedades se comportan igual:

{{< ilustra id="ud03-herencia" alt="Árbol con body, article, h1 y p. El color puesto en body llega a todos los descendientes. El borde puesto en article se queda en article y no pasa a h1 ni a p." pie="El color baja a los hijos; el borde se queda donde se pone." >}}

##### Propiedades Heredables (Por defecto)

Afectan principalmente al texto y la tipografía:

- `color`
- `font-family`, `font-size`, `font-weight`
- `line-height`, `letter-spacing`
- `text-align`, `visibility`

##### Propiedades No Heredables

Afectan a la caja física, fondo y disposición espacial:

- `margin`, `padding`
- `border`, `border-radius`
- `background` (color e imágenes)
- `width`, `height`, `display`, `position`

##### Control Explícito de Herencia: Valores Universales

**`inherit`** Fuerza al elemento a tomar el mismo valor que tenga su contenedor padre directo (incluso en propiedades no heredables como `border: inherit;`). **`initial`** Restablece la propiedad al valor por defecto fijado en la especificación oficial de la {{< g "w3c" "W3C" >}}. **`unset`** Si la propiedad es heredable actúa como `inherit`; en caso contrario, actúa como `initial`. **Ejercicio CSS 8:** Herencia en el Cuerpo del Documento Aplica estilos al elemento `<body>` y comprueba cómo se propagan a los párrafos y enlaces internos. [Resolver Ejercicio 8](/ud03-css/ud03-practicas/)

### 2. Cálculo Riguroso de la Especificidad

Cuando dos o más reglas compiten por dar estilo al mismo elemento, el navegador calcula una puntuación de **especificidad** dividida en cuatro categorías `(A, B, C, D)`:

| Categoría             | Tipo de Selector                                               | Peso | Ejemplo                                             |
|-----------------------|----------------------------------------------------------------|------|-----------------------------------------------------|
| A: En línea           | Atributo `style="..."`                                         |      | `<p style="color: red;">`                           |
| B: Identificadores    | Selector de ID (`#id`)                                         |      | `#menu-principal`                                   |
| C: Clases y Atributos | Clases (`.btn`), Atributos (`[type]`), Pseudoclases (`:hover`) |      | `.nav-link:hover` → (2 clases/estados: 0, 0, 2, 0)  |
| D: Elementos          | Etiquetas HTML (`p`, `div`) y Pseudoelementos (`::before`)     |      | `article p::first-line` → (0, 0, 0, 3)              |
| Sin valor             | Universal (`*`), Combinadores (`>`, `+`, `~`), `:where()`      |      | `div > *` → Aporta solo el peso de div (0, 0, 0, 1) |

{{< ilustra id="ud03-especificidad" alt="Tres reglas cambian el color del mismo párrafo. El selector p puntúa 0 0 0 1, el selector .aviso puntúa 0 0 1 0 y el selector #intro puntúa 0 1 0 0. Gana #intro, porque se compara de izquierda a derecha." pie="Se compara columna a columna desde la izquierda, como en un número: gana #intro." >}}

##### Ejemplo Práctico de Resolución de Conflictos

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

Comprueba la demostración interactiva: [Ver demo de herencia en navegador](https://lorenalresusta.github.io/LM/css/archivos/ejemplo_herencia.html)

### 3. Arquitectura Limpia: `!important` y `@layer`

> [!WARNING]
> **¡Regla de oro profesional — Evita !important !**
>
> Agregar `!important` al final de una declaración anula por la fuerza el cálculo natural de la especificidad. Aunque parece una solución rápida para sobrescribir estilos rebeldes, rompe el principio de cascada y hace que el mantenimiento a largo plazo sea una pesadilla. En su lugar, aumenta la especificidad del selector o reordena los archivos CSS.

##### La Solución Moderna en CSS3+: Capas de Cascada (`@layer`)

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

> [!TIP]
> **¿Tu estilo no se aplica?** Pulsa F12, selecciona el elemento y mira el panel de estilos: las reglas tachadas han perdido frente a otra más específica. Es más rápido que probar con `!important`.

## 6. Fondos en CSS ( Backgrounds ) {#t-06}

Las propiedades de fondo permiten controlar el aspecto visual detrás del contenido de cualquier elemento HTML. Desde colores planos y gradientes modernos hasta imágenes fijas con efectos de desplazamiento, {{< g "css" "CSS" >}} ofrece un control exhaustivo de cada capa de fondo.

### 1. Propiedades de Fondo Fundamentales

##### `background-color`

Define el color de relleno del contenedor. Admite nombres (`coral`), HEX (`#0d6efd`), RGB y RGBA con transparencia.

`background-color: rgba(13, 110, 253, 0.15);`

##### `background-image`

Carga una o más imágenes mediante la función `url()` o gradientes generados por CSS.

`background-image: url("fondo.jpg");`

##### `background-repeat`

Controla la repetición del mosaico: `repeat`, `no-repeat`, `repeat-x` o `repeat-y`.

`background-repeat: no-repeat;`

##### `background-position`

Posición inicial de la imagen dentro de la caja: `center`, `top right`, o en coordenadas porcentuales/píxeles.

`background-position: center top;`

##### `background-size`

Escala la imagen: `cover` (llena el área recortando), `contain` (se ajusta completa sin cortes) o dimensiones fijas.

`background-size: cover;`

##### `background-attachment`

Determina si el fondo se desplaza con el scroll (`scroll`) o se queda anclado a la pantalla (`fixed`, efecto Parallax).

`background-attachment: fixed;`

##### Propiedad Abreviada (*Shorthand*) `background`

Permite condensed en una única declaración todas las propiedades de fondo en el orden canónico:

``` css
/* color | image | position / size | repeat | attachment */
.hero-banner {
    background: #0d6efd url("hero.webp") center / cover no-repeat fixed;
}
```

### 2. Visor Interactivo de Ejemplos en Vivo

Selecciona uno de los ejemplos guiados para analizar simultáneamente su código HTML/CSS y su renderizado en tiempo real:

1\. Color de Página Código Fuente

Resultado Renderizado

Referencia oficial MDN sobre Backgrounds Explora la lista completa de propiedades y soporte para gradientes lineales y cónicos. [MDN Background](https://developer.mozilla.org/es/docs/Web/CSS/background)

## 7. Tipografía y Estilos de Texto en CSS {#t-07}

El texto es el medio principal de comunicación en la web. {{< g "css" "CSS" >}} distingue claramente entre las propiedades que definen la **fuente o tipografía** (familia, peso, tamaño) y las propiedades que dan **formato y alineación al texto** (espaciado, interlineado, transformación y decoraciones).

##### Propiedades de Fuente (`font-*`)

- **`font-family`:** Pila tipográfica con familias de respaldo (ej: `system-ui, -apple-system, sans-serif`).
- **`font-size`:** Tamaño del glifo. Se recomienda el uso de `rem` para accesibilidad (ej: `1rem` = 16px).
- **`font-weight`:** Grosor o peso del trazo: `normal (400)`, `bold (700)` o de `100` a `900`.
- **`font-style`:** Inclinación del carácter: `normal`, `italic` (cursiva real) u `oblique`.

`font: italic 700 1.25rem/1.5 system-ui, sans-serif;`

##### Propiedades de Texto (`text-*` y espaciado)

- **`color`:** Color de los caracteres tipográficos (HEX, RGB, HSL).
- **`text-align`:** Alineación horizontal: `left`, `center`, `right`, `justify`.
- **`text-decoration`:** `none` (quitar subrayado a links), `underline`, `line-through`.
- **`text-transform`:** `uppercase` (MAYÚSCULAS), `lowercase` o `capitalize`.
- **`line-height`:** Interlineado vertical. Se recomienda valor sin unidad (ej: `1.6`).
- **`letter-spacing`:** Espaciado horizontal entre letras individuales.

> [!NOTE]
> **Pauta de accesibilidad WCAG para lectura ergonómica**
>
> Para garantizar una óptima legibilidad en pantallas digitales, se recomienda un `line-height` de entre **1.5 y 1.7**, contrastes de color texto/fondo con ratio mínimo de 4.5:1 y una longitud máxima de línea de aproximadamente **65 a 75 caracteres** (`max-width: 65ch;`).

### 2. Visor Interactivo de Ejemplos Tipográficos

Selecciona uno de los ejemplos guiados para analizar simultáneamente su código HTML/CSS y su renderizado en tiempo real:

1\. Colores y Alineación Código Fuente

Resultado Renderizado

Tipografías Web Libres (Google Fonts) Aprende a integrar fuentes personalizadas mediante {{< g "etiqueta" "etiquetas" >}} `<link>` y reglas `@import`. [Explorar Google Fonts](https://fonts.google.com/)

## 8. Enlaces y Tablas en CSS {#t-08}

Los {{< g "hipervinculo" "hipervínculos" >}} son el eje de navegación de la web, y las tablas representan datos tabulares estructurados. {{< g "css" "CSS" >}} permite transformar enlaces básicos en botones interactivos y barras de navegación completas, así como dotar a las tablas de diseños limpios, cebrados y adaptados a dispositivos móviles.

### 1. Estilización de Enlaces y Menús

##### Estados Dinámicos (LVHA)

Control de la experiencia de usuario según la interacción:

- a:link { color: \#0d6efd; }
- a:visited { color: \#6c757d; }
- a:hover { text-decoration: underline; }
- a:active { color: \#fd7e14; }

##### Enlaces tipo Botón (Button Boxes)

Transforma un enlace en línea en un botón pulsable ergonómico:

``` css
a.boton {
    display: inline-block;
    padding: 0.5rem 1.25rem;
    background-color: #0d6efd;
    color: #ffffff;
    text-decoration: none;
    border-radius: 0.375rem;
    transition: background 0.2s;
}
```

##### Barras de Navegación

Construidas semánticamente mediante listas no ordenadas:

``` css
/* Menú horizontal con flexbox */
nav ul {
    list-style: none;
    display: flex;
    gap: 1rem;
    padding: 0;
}
```

### 2. Propiedades de Tablas en CSS

##### `border-collapse: collapse;`

Por defecto, las tablas HTML separan los bordes de cada celda. La propiedad `border-collapse: collapse;` unifica los bordes adyacentes en una única línea delgada, logrando un diseño moderno y compacto.

`table { border-collapse: collapse; width: 100%; }`

##### Cebrado y Resaltado (*Zebra Striping*)

Mejora la velocidad de escaneo visual de datos alternando el color de fondo de las filas pares con `:nth-child(even)` y resaltando la fila sobre la que pasa el ratón con `tr:hover`.

`tbody tr:nth-child(even) { background: #f8f9fa; }`

### 3. Visor Interactivo de Ejemplos

Explora los ejemplos guiados organizados por categoría para ver el código fuente y su resultado interactivo:

1\. Enlaces Básicos Código Fuente

Resultado Renderizado

Tablas ergonómicas en {{< g "bootstrap" "Bootstrap" >}} 5.3 Aprende a envolver tablas en contenedores `.table-responsive` para navegación táctil sin desbordamientos. [Ver Bootstrap Tablas](/ud03-css/ud03-teoria/#t-14)

## 9. Imágenes y Bordes en CSS {#t-09}

El tratamiento de imágenes y el diseño de bordes definen la personalidad visual de una interfaz web. {{< g "css" "CSS" >}} moderno proporciona propiedades de ajuste como `object-fit` y `aspect-ratio`, esquinas redondeadas con `border-radius` y sombras profundas mediante `box-shadow` sin recurrir a trucos de edición de imagen.

### 1. Bordes, Sombras y Redondeo

##### `border` (Grosor, Estilo, Color)

Bordes sólidos, punteados o discontinuos:

`border: 2px solid #0d6efd;`

##### `border-radius` (Esquinas)

Curvatura de esquinas. Con `50%` crea avatares o círculos perfectos:

`border-radius: 0.5rem; /* o 50% */`

##### `box-shadow` (Elevación)

Sombra para generar profundidad visual y sensación de elevación:

`box-shadow: 0 4px 6px rgba(0,0,0,0.1);`

### 2. Ajuste Profesional de Imágenes en CSS Moderno

{{< ilustra id="ud03-object-fit" alt="Una foto apaisada dentro de una caja cuadrada con tres valores de object-fit. fill la deforma, contain la muestra entera y deja huecos, y cover llena la caja y recorta los lados." pie="La misma foto en la misma caja: fill deforma, contain deja huecos y cover recorta." >}}

##### `object-fit: cover;` — Cero Distorsión

Al fijar un ancho y alto a una imagen, esta suele achatarse o deformarse. Con `object-fit: cover;`, la imagen conserva su proporción de aspecto rellenando el contenedor y recortando los sobrantes suavemente (igual que `background-size: cover`).

``` css
.avatar {
    width: 80px;
    height: 80px;
    object-fit: cover;
    border-radius: 50%;
}
```

##### `aspect-ratio: 16 / 9;` — Estabilidad CLS

Propiedad moderna estándar de CSS que reserva el espacio exacto de la imagen antes de que se descargue, evitando saltos bruscos en el contenido de la página (*Cumulative Layout Shift*).

``` css
.miniatura-video {
    width: 100%;
    aspect-ratio: 16 / 9;
    object-fit: cover;
}
```

### 3. Visor Interactivo de Ejemplos

Selecciona uno de los 9 ejemplos de maquetación y formateo de imágenes para inspeccionar su código y comportamiento:

1\. Tamaño y Bordes Código Fuente

Resultado Renderizado

Utilidades de Imágenes en {{< g "bootstrap" "Bootstrap" >}} 5.3 Aprende a usar clases nativas como `.img-fluid`, `.rounded`, `.rounded-circle` y `.shadow`. [Ver Bootstrap Media](/ud03-css/ud03-teoria/#t-14)

## 10. Diseño Visual I: Modelo de Cajas y Posición {#t-10}

En el motor de renderizado de cualquier navegador web, **absolutamente todo elemento HTML es una caja rectangular**. El Modelo de Cajas (*Box Model*) y los esquemas de posicionamiento constituyen las reglas fundamentales que determinan las dimensiones y la ubicación de cada elemento en la pantalla.

### 1. El Modelo de Cajas (*Box Model*)

Cada caja de {{< g "css" "CSS" >}} está formada concéntricamente por cuatro áreas diferenciadas, desde el interior hacia el exterior:

![Esquema del Modelo de Cajas: Content, Padding, Border, Margin](https://lorenalresusta.github.io/LM/css/imagenes/modelo_cajas.png)

##### Contenido (Content)

El núcleo donde se renderiza el texto, imagen, video u otros elementos hijos. Dimensionado por `width` y `height`.

##### Relleno (Padding)

Espacio libre interior transparente entre el contenido y el borde. Hereda el color o imagen de fondo del elemento.

##### Borde (Border)

Línea que delimita el padding del exterior. Puede ser visible o transparente, con estilos sólidos, punteados o redondeados.

##### Margen (Margin)

Espacio exterior que separa la caja de las cajas vecinas. Siempre es transparente y permite el centrado automático (`margin: 0 auto;`).

##### La propiedad `box-sizing: border-box;`

En el modelo tradicional de CSS (`content-box`), si un elemento medía `width: 300px` y se le añadía `padding: 20px` y `border: 5px`, el ancho total en pantalla se convertía en **350px** (300 + 40 + 10), provocando desbordamientos de página y descuadres en cuadrículas.

Con **`box-sizing: border-box;`**, el `padding` y el `border` se restan hacia dentro del ancho especificado. Si pides 300px, medirá **exactamente 300px**.

``` css
*, *::before, *::after {
    box-sizing: border-box;
}
```

### 2. Tipos de Visualización: La Propiedad `display`

##### Bloque

Ocupa todo el ancho disponible del contenedor padre. Empieza en una nueva línea y respeta `width`, `height`, `margin` y `padding` (ej: `<div>`, `<p>`, `<h1>`).

##### En Línea

Ocupa solo el ancho justo de su contenido. Fluye dentro del texto, no crea saltos de línea y **no** admite `width` ni `height` (ej: `<span>`, `<a>`, `<strong>`).

##### Bloque en Línea

Lo mejor de ambos mundos: se alinea horizontalmente sin salto de línea como un elemento inline, pero acepta dimensiones exactas de `width` y `height` (ej: botones, tarjetas flotantes).

##### Ocultación Total

Elimina completamente el elemento del renderizado de la página: no ocupa espacio visual ni interactivo en el flujo del documento.

### 3. Esquemas de Posicionamiento (`position`)

La propiedad `position` define la mecánica para desplazar o anclar una caja en la pantalla mediante las coordenadas `top`, `bottom`, `left`, `right` y el orden de capas `z-index`:

| Valor      | En el Flujo Normal | Comportamiento y Uso Típico                                                                                                                                                             |
|------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `static`   |                    | Posición natural según el orden HTML. Las propiedades `top`, `left`, etc. y `z-index` no tienen ningún efecto.                                                                          |
| `relative` |                    | Se desplaza respecto a su posición original sin alterar a los elementos vecinos. **Uso esencial:** Servir como contenedor de referencia para hijos con `position: absolute`.            |
| `absolute` |                    | Se posiciona respecto al ancestro posicionado más cercano (que tenga `relative`, `absolute` o `fixed`). El resto de elementos actúan como si no existiera.                              |
| `fixed`    |                    | Anclado directamente a la ventana gráfica del navegador (*viewport*). Permanece siempre visible aunque el usuario haga scroll (ej: barras superiores fijas, botones flotantes de chat). |
| `sticky`   |                    | Actúa como `relative` hasta que el scroll de la página alcanza un umbral definido (ej: `top: 0;`), momento en el cual se "pega" como `fixed` mientras dure su contenedor padre.         |

##### Boceto Estructural y Flujo Visual

Inspecciona el prototipo de estructura básica de cajas dividido en cabecera, navegación lateral y cuerpo principal.

[Abrir Demostración Visual](https://lorenalresusta.github.io/LM/css/archivos/ejemplos/pruebas_visual1.html)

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

> [!TIP]
> **Empieza tus hojas de estilo con** `* { box-sizing: border-box; }`. Así el ancho que escribes es el que mide la caja, con el relleno y el borde incluidos.

## 11. Diseño Visual II: Flotantes, Overflow y Border-Image {#t-11}

Históricamente, la propiedad `float` fue el recurso más utilizado para maquetar columnas en la web antes de la llegada de Flexbox y Grid. Comprender el funcionamiento de los flotantes, las soluciones a su colapso (*clearfix*), el control de desbordamiento (`overflow`) y el uso avanzado de `border-image` es fundamental para dominar la arquitectura visual de {{< g "css" "CSS" >}}.

### 1. Elementos Flotantes (`float`) y Limpieza (`clear`)

La propiedad `float` saca a un elemento del flujo normal del documento y lo desplaza a la izquierda (`left`) o a la derecha (`right`), permitiendo que el contenido de texto que le sigue fluya alrededor de él (como en las columnas de una revista).

##### Comportamiento de `float: left | right;`

- El elemento flotante debe tener un ancho (`width`) definido; si no, se encogerá al mínimo de su contenido.
- Los elementos posteriores fluirán abrazando al elemento flotante.
- Los elementos anteriores no se ven afectados en absoluto.

`img.flotante { float: left; margin: 0 1rem 1rem 0; }`

##### La Propiedad `clear: both;`

Indica que un elemento **no permite** flotantes a sus lados. Se fuerza a sí mismo a descender por debajo de cualquier caja flotante adyacente:

`footer { clear: both; /* Se coloca bajo las columnas flotantes */ }`

##### El Problema del Colapso de Altura (*Float Collapse*)

Al flotar todos los elementos dentro de un contenedor padre, el contenedor "no detecta" la altura de sus hijos flotantes y **su altura colapsa a 0 píxeles**, provocando que los fondos y bordes del padre desaparezcan o se monten sobre el contenido siguiente.

![Problema del colapso de flotantes](https://lorenalresusta.github.io/LM/css/imagenes/float_problemas.png)

##### Tres Soluciones para Reparar el Colapso:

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

> [!TIP]
> **Consejo de arquitectura moderna:**
>
> En el desarrollo web profesional de hoy en día, `float` solo se usa para colocar imágenes dentro de párrafos de texto. Para maquetar páginas enteras en columnas o rejillas, se utilizan **CSS Flexbox** o **CSS Grid** (o el sistema Grid de {{< g "bootstrap" "Bootstrap" >}}).

### 2. Control de Desbordamiento: La Propiedad `overflow`

Cuando el contenido interior de una caja excede las dimensiones de ancho o alto asignadas, la propiedad `overflow` decide cómo se gestiona el excedente:

##### Visible (Por defecto)

El contenido sobresale visualmente por fuera de los límites de la caja sin cortarse.

##### Oculto / Recortado

Todo lo que supere las dimensiones de la caja queda recortado de forma invisible.

##### Scroll Automático

El navegador muestra barras de scroll únicamente si el contenido excede el espacio disponible.

##### Scroll Permanente

Fuerza a mostrar siempre las barras de desplazamiento, incluso si el contenido cabe holgadamente.

### 3. Bordes Gráficos Avanzados: `border-image`

La propiedad `border-image` permite utilizar un archivo gráfico externo para dibujar un marco decorativo complejo. El navegador divide la imagen en una cuadrícula de **9 regiones** (4 esquinas, 4 lados y 1 centro):

![Corte en 9 regiones con border-image-slice](https://lorenalresusta.github.io/LM/css/imagenes/border-image_regiones_slice.png) División en 9 regiones de corte

##### Subpropiedades de `border-image`:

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

### Actividades Prácticas Relacionadas

##### Ejercicio CSS 9

Maquetación en tres columnas flotantes con anchos porcentuales y limpieza de flujo.

[Resolver Ejercicio 9](/ud03-css/ud03-practicas/)

##### Ejercicio CSS 10

Construcción de un esquema completo de sitio web utilizando técnicas de layout.

[Resolver Ejercicio 10](/ud03-css/ud03-practicas/)

## 12. Maquetación de Páginas Web ( Homepages ) {#t-12}

La maquetación (*layout*) es el arte de estructurar armónicamente los diferentes bloques de un sitio web: cabeceras, menús de navegación, barras laterales, áreas de contenido y pies de página. Comprender su evolución histórica y los estándares actuales es clave para cualquier desarrollador frontend.

### 1. Evolución Histórica de los Sistemas de Maquetación

##### Maquetación con Tablas `<table>`

Se usaban tablas HTML invisibles anidadas para forzar columnas. **Totalmente obsoleto:** código farragoso, nula accesibilidad e imposible adaptación a pantallas móviles.

##### Maquetación con Flotantes (`float`)

Uso de divisiones (`<div>`) con `float: left` y porcentajes. Requirió complejos trucos de *clearfix* y cálculos matemáticos para compensar márgenes.

##### Flexbox y CSS Grid

Sistemas nativos bidimensionales y unidimensionales. Alineación perfecta, reordenación semántica, espacios automáticos con `gap` y diseño 100% {{< g "responsive" "responsive" >}} sin trucos.

### 2. Anatomía de una Portada (*Homepage*)

**`<header>` + `<nav>`** — Cabecera corporativa, logotipo y barra de navegación **`<aside>`** Barra lateral (Sidebar), filtros o enlaces secundarios **`<main>`** Contenido principal, artículos destacados y llamadas a la acción **`<footer>`** — Pie de página, créditos legales, enlaces y redes sociales

### 3. Visor Interactivo de Estructuras de Página

Selecciona uno de los ejemplos clásicos para inspeccionar cómo se estructuran las columnas y la cabecera en el código:

1\. Homepage Clásica con Barra Lateral Código Fuente

Resultado Renderizado

Siguiente lección: Diseño Web Adaptativo Descubre cómo adaptar estas estructuras a cualquier tamaño de pantalla mediante Media Queries y Mobile-First. [Ir a Diseño Adaptativo](/ud03-css/ud03-teoria/#t-13)

## 13. Diseño Web Adaptativo y Responsive {#t-13}

[Diapositivas](https://nachoiborraies.github.io/htmlcss/md/es/slides/03d.html) [PDF](https://nachoiborraies.github.io/htmlcss/md/es/03d.pdf)

El **Diseño Web Adaptativo y Responsive** es la disciplina que garantiza que una interfaz web ofrezca una experiencia visual y funcional óptima en cualquier dispositivo y resolución: desde smartphones y tablets hasta pantallas panorámicas de escritorio.

![Diseño web adaptable a múltiples dispositivos](https://lorenalresusta.github.io/LM/css/imagenes/adaptativo1.png)

### 1. Resoluciones, Estrategias y la Etiqueta *Viewport*

##### Puntos de Ruptura Habituales (*Breakpoints*)

- **xs** (\< 576px) Smartphones compactos
- **sm** (≥ 576px) Móviles en horizontal
- **md** (≥ 768px) Tablets
- **lg** (≥ 992px) Monitores de portátil / escritorio
- **xl / xxl** (≥ 1200px) Pantallas grandes y Ultra-Wide

##### Gestión del *Viewport*

Sin esta {{< g "etiqueta" "etiqueta" >}} obligatoria en el `<head>`, los navegadores móviles asumen una resolución de escritorio de 980px y alejan la página haciéndola ilegible:

`<meta name="viewport" content="width=device-width, initial-scale=1.0">`

- `width=device-width`: Iguala el ancho virtual de la web al ancho físico real de la pantalla.
- `initial-scale=1.0`: Establece el zoom inicial al 100% sin escalados forzados.

### 2. Media Queries (`@media`) y Filosofía *Mobile-First*

Las *Media Queries* permiten aplicar bloques de reglas {{< g "css" "CSS" >}} condicionales cuando la pantalla del dispositivo cumple ciertos requisitos de resolución o tipo de medio:

``` css
/* 1. Estilos base (Mobile-First: para móviles pequeños) */
.columna {
    width: 100%;
    margin-bottom: 1rem;
}

/* 2. Media Query para tablets y pantallas medianas */
@media (min-width: 768px) {
    .columna {
        width: 50%;
        float: left;
    }
}

/* 3. Media Query para pantallas de escritorio */
@media (min-width: 1200px) {
    .columna {
        width: 25%;
    }
}
```

![Ejemplo de cajas adaptadas con media queries](https://lorenalresusta.github.io/LM/css/archivos/15_disenyo_adaptativo2_files/03_ejemplo_media_queries.png) **Ejercicio CSS 14:** Media Queries Crea un diseño {{< g "responsive" "responsive" >}} que pase de una a dos columnas según el ancho del dispositivo mediante `@media`. [Resolver Ejercicio 14](/ud03-css/ud03-practicas/)

### 3. Maquetación Unidimensional con Flexbox

Flexbox (*Flexible Box Module*) organiza los elementos a lo largo de un eje principal (fila o columna). Sus propiedades más esenciales son:

##### Propiedades del Contenedor (Padre)

- `display: flex;`: Activa el contexto flexible.
- `flex-direction: row | column;`: Eje de disposición.
- `justify-content: space-between | center;`: Distribución en el eje principal.
- `align-items: center | stretch;`: Alineación en el eje cruzado.
- `flex-wrap: wrap;`: Permite que las cajas bajen de fila si no caben.
- `gap: 1rem;`: Espacio uniforme nativo entre hijos.

##### Propiedades de los Ítems (Hijos)

- `flex-grow: 1;`: Factor de crecimiento para ocupar el espacio restante.
- `flex-shrink: 1;`: Factor de encogimiento si falta espacio.
- `flex-basis: 250px;`: Tamaño base de partida antes de distribuir.
- `flex: 1 1 250px;`: Shorthand de grow, shrink y basis.
- `order: 1;`: Permite cambiar el orden visual sin alterar el HTML.

![Ejemplo de adaptación de cajas con Flexbox](https://lorenalresusta.github.io/LM/css/archivos/15_disenyo_adaptativo2_files/03_ejemplo_flexbox.png)

### 4. Maquetación Bidimensional con CSS Grid

CSS Grid permite definir simultáneamente filas y columnas, asignando a cada celda tamaños en píxeles, porcentajes o la unidad fraccional `fr` (fracción del espacio disponible):

``` css
.rejilla-moderna {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
}
```

**Ejercicio CSS 15:** Diseño con Flexbox y Grid Aplica Flexbox y cuadrículas fluidas para lograr una interfaz totalmente responsive. [Resolver Ejercicio 15](/ud03-css/ud03-practicas/)

{{< ilustra id="ud03-grid" alt="La misma rejilla de tarjetas con repeat, auto-fit y minmax en tres anchuras. En una pantalla ancha caben cuatro columnas, en una tableta dos y en un móvil una." pie="Una sola línea de CSS: el navegador calcula cuántas columnas de al menos 280 píxeles caben." >}}

## 14. Frameworks de Diseño: Bootstrap 5.3 {#t-14}

[Diapositivas](https://nachoiborraies.github.io/htmlcss/md/es/slides/03e.html) [PDF](https://nachoiborraies.github.io/htmlcss/md/es/03e.pdf)

**{{< g "bootstrap" "Bootstrap" >}}** es el framework frontend más popular y consolidado del mundo para diseñar sitios web ergonómicos, rápidos y 100% responsivos (*mobile-first*). Proporciona un completo sistema de rejilla, clases de utilidad y componentes interactivos accesibles.

### 1. Integración en Proyectos Web

Para utilizar Bootstrap 5.3 en cualquier proyecto web, basta con vincular su hoja de estilos compilada en el `<head>` y su archivo {{< g "javascript" "JavaScript" >}} al final del `<body>` (a través de un CDN de alta velocidad o descargando los archivos locales):

``` html
<!-- 1. CSS de Bootstrap en el <head> -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<!-- 2. JS Bundle (incluye Popper para dropdowns) antes del cierre de </body> -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

### 2. El Sistema de Rejilla (*Grid* de 12 Columnas)

La rejilla de Bootstrap se basa en Flexbox y consta de tres niveles jerárquicos: **Contenedor** (`.container` o `.container-fluid`) → **Fila** (`.row`) → **Columnas** (`.col-*`). Cada fila se subdivide en un total de **12 columnas**:

``` html
<div class="container">
    <div class="row g-3">
        <!-- 3 columnas de 4 casillas cada una en pantallas medianas (4 x 3 = 12) -->
        <div class="col-md-4"><div class="p-3 bg-white border">Columna 1</div></div>
        <div class="col-md-4"><div class="p-3 bg-white border">Columna 2</div></div>
        <div class="col-md-4"><div class="p-3 bg-white border">Columna 3</div></div>
    </div>
</div>
```

![Rejilla de 3 columnas de Bootstrap](https://lorenalresusta.github.io/LM/css/archivos/16_bootstrap_files/03_ejemplo_bootstrap.png)

{{< ilustra id="ud03-bootstrap" alt="Una fila de Bootstrap dividida en 12 columnas. Debajo, tres repartos que suman 12: col-4 tres veces, col-8 más col-4, y col-3 más col-6 más col-3." pie="Cada fila suma 12: los números de las clases dicen cuántas columnas ocupa cada caja." >}}

##### Márgenes y Rellenos (`m-*`, `p-*`)

Escala de 0 a 5 con modificadores direccionales:

- `m-3` / `p-3`: Margen o padding general (1rem = 16px).
- `mt-*` (top), `mb-*` (bottom), `ms-*` (start/left), `me-*` (end/right).
- `mx-auto`: Centrado horizontal automático de bloques.

##### Espaciado de Rejilla (`gap-*`, `g-*`)

Separación automática entre filas y columnas de la rejilla:

- `g-3` / `g-4`: Margen de separación uniforme entre columnas `.row`.
- `gy-4` (espacio vertical) y `gx-3` (espacio horizontal).
- `gap-*`: Espaciado directo para contenedores `d-flex`.

**Ejercicio {{< g "css" "CSS" >}} 16:** Rejilla y Espaciados de Bootstrap Diseña una cuadrícula adaptable a móviles y escritorios utilizando `.container`, `.row` y `.col-*`. [Resolver Ejercicio 16](/ud03-css/ud03-practicas/)

### 3. Formularios y Botones Ergonómicos

Bootstrap transforma los controles toscos de HTML en elementos modernos y accesibles con clases especializadas:

``` html
<form>
    <div class="mb-3">
        <label for="email" class="form-label">Correo electrónico:</label>
        <input type="email" class="form-control" id="email" placeholder="usuario@ejemplo.com">
    </div>
    <div class="form-check mb-3">
        <input type="checkbox" class="form-check-input" id="recordar">
        <label class="form-check-label" for="recordar">Recordarme</label>
    </div>
    <button type="submit" class="btn btn-primary shadow-sm">Enviar datos</button>
</form>
```

![Formulario con estilos de Bootstrap](https://lorenalresusta.github.io/LM/css/archivos/16_bootstrap_files/03_ejemplo_form_bootstrap.png)

##### Paleta Semántica de Botones (`.btn-*`)

**Ejercicio CSS 17:** Formularios en Bootstrap Construye un {{< g "formulario" "formulario" >}} con validaciones, controles estilizados y botones de acción. [Resolver Ejercicio 17](/ud03-css/ud03-practicas/)

### 4. Componentes Interactivos Clave

##### Barras de Navegación (`.navbar`)

Soporte completo para menú hamburguesa desplegable (`navbar-toggler`), listas colapsables y menús dropdown.

![Barra de navegación de Bootstrap](https://lorenalresusta.github.io/LM/css/archivos/16_bootstrap_files/03_bootstrap_navbar.png)

##### Alertas e Insignias (`.alert` / `.badge`)

Mensajes informativos contextuales y {{< g "etiqueta" "etiquetas" >}} numéricas o de estado visualmente atractivas.

> [!TIP]
> Operación completada con éxito.

Bandeja de entrada

{{< practicaen "ud03-css/ud03-practicas#p-15" "ud03-css/ud03-practicas#p-16" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD3](/ud03-css/ud03-juego/): quiz, parejas y caza de errores.
