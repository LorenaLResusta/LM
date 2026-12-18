+++
title = "1. Tipos de Hojas de Estilo en CSS"
weight = 1
aliases = ["/css/archivos/01_tipos_hojas.html"]
+++

El lenguaje **{{< g "css" "CSS" >}}** (*Cascading Style Sheets*) fue diseñado con un principio clave de la arquitectura web: **separar el contenido y la estructura semántica (HTML) de la presentación y el diseño visual (CSS)**. Para aplicar reglas de estilo a un documento web existen tres métodos fundamentales, además de directivas modulares de importación.

> **Nota: Principio de separación de responsabilidades**
>
> Mantener el diseño en archivos independientes no solo hace el código más limpio y legible, sino que acelera notablemente la carga de las páginas web gracias a la memoria caché de los navegadores.

## Tres Formas de Insertar CSS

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

### La directiva de importación modular: `@import`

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

## Comparativa de Métodos

| Método               | Ubicación                              | Ámbito                       | Aprovecha Caché | Recomendación |
|----------------------|----------------------------------------|------------------------------|-----------------|---------------|
| En línea (*Inline*)  | Atributo `style="..."`                 | Elemento individual          |                 |               |
| Interna (*Embedded*) | Elemento `<style>` en `<head>`         | Una sola página HTML         |                 |               |
| Externa (*Linked*)   | Archivo `.css` + etiqueta `<link>`     | Múltiples páginas del portal |                 |               |
| Regla `@import`      | Primera línea dentro de un archivo CSS | Según el archivo destino     |                 |               |

## Orden de Prioridad en Cascada

¿Qué ocurre si para un mismo elemento (por ejemplo, un `<p>`) se declaran reglas contradictorias en los diferentes tipos de hojas? El navegador resuelve el conflicto evaluando el orden de la **cascada**:

Hoja Externa

Aplica los estilos generales de todo el sitio web. Es la base de diseño corporativo.

Hoja Interna

Sobrescribe a la hoja externa si está declarada después en el `<head>` o tiene {{< g "selector" "selectores" >}} más específicos.

Estilo en Línea

El estilo en línea dentro de la etiqueta HTML sobrescribe tanto a hojas internas como externas para esa propiedad concreta.

> **Nota: Regla del orden en el documento**
>
> Entre hojas de estilo externas e internas, en caso de igualdad de especificidad, **la última que aparezca leída en el código HTML prevalecerá sobre las anteriores**. Por este motivo, siempre enlazamos librerías externas como {{< g "bootstrap" "Bootstrap" >}} antes que nuestro propio archivo `estilos.css`.

## Actividades Prácticas Guiadas

Pon a prueba los conceptos aprendidos resolviendo los siguientes ejercicios prácticos de nuestro taller de CSS:

###### Ejercicio CSS 1

Aplicar estilos en línea directamente al primer párrafo de un documento web base.

[Resolver Ejercicio 1](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_01)

###### Ejercicio CSS 2

Incrustar una hoja de estilo interna mediante `<style>` para formatear párrafos y comprobar la cascada.

[Resolver Ejercicio 2](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_02)

###### Ejercicio CSS 3

Crear un archivo externo `estilos.css`, vincularlo con `<link>` y analizar la resolución de conflictos.

[Resolver Ejercicio 3](../../ud03-css/practicas/15-boletin-de-ejercicios-practicos/#ej_03) Documento HTML base para los ejercicios Plantilla mínima necesaria para realizar las prácticas 1, 2 y 3. [Ver código base](../../css/archivos/codigo_html_base.html)
