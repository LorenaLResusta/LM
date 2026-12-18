+++
title = "12. Maquetación de Páginas Web ( Homepages )"
weight = 12
aliases = ["/css/archivos/13_Ejemplos_Homepages.html"]
+++

La maquetación (*layout*) es el arte de estructurar armónicamente los diferentes bloques de un sitio web: cabeceras, menús de navegación, barras laterales, áreas de contenido y pies de página. Comprender su evolución histórica y los estándares actuales es clave para cualquier desarrollador frontend.

## 1. Evolución Histórica de los Sistemas de Maquetación

###### Maquetación con Tablas `<table>`

Se usaban tablas HTML invisibles anidadas para forzar columnas. **Totalmente obsoleto:** código farragoso, nula accesibilidad e imposible adaptación a pantallas móviles.

###### Maquetación con Flotantes (`float`)

Uso de divisiones (`<div>`) con `float: left` y porcentajes. Requirió complejos trucos de *clearfix* y cálculos matemáticos para compensar márgenes.

###### Flexbox y CSS Grid

Sistemas nativos bidimensionales y unidimensionales. Alineación perfecta, reordenación semántica, espacios automáticos con `gap` y diseño 100% {{< g "responsive" "responsive" >}} sin trucos.

## 2. Anatomía de una Portada (*Homepage*)

**`<header>` + `<nav>`** — Cabecera corporativa, logotipo y barra de navegación **`<aside>`** Barra lateral (Sidebar), filtros o enlaces secundarios **`<main>`** Contenido principal, artículos destacados y llamadas a la acción **`<footer>`** — Pie de página, créditos legales, enlaces y redes sociales

## 3. Visor Interactivo de Estructuras de Página

Selecciona uno de los ejemplos clásicos para inspeccionar cómo se estructuran las columnas y la cabecera en el código:

1\. Homepage Clásica con Barra Lateral Código Fuente

Resultado Renderizado

Siguiente lección: Diseño Web Adaptativo Descubre cómo adaptar estas estructuras a cualquier tamaño de pantalla mediante Media Queries y Mobile-First. [Ir a Diseño Adaptativo](../../ud03-css/teoria/13-diseno-web-adaptativo-y-responsive/)
