---
title: "UD4 · Teoría"
weight: 1
bookToc: true
aliases: ["/xml/tema02_xml_dtd.html", "/xml/tema03_xml_xpath.html", "/xml/index.html"]
---

# UD4 · XML

Apartados de teoría de la unidad, en orden. Las prácticas de cada apartado están enlazadas al final.

## 1. DTD {#t-01}

### Tema 2: Definición de Tipos de Documento (DTD)

Estructura de reglas {{< g "dtd" "DTD" >}}, declaración de elementos simples y compuestos, definición de atributos, entidades y validación de XML.

[Pantalla completa](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.pdf) [PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.pdf) [ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.odt)

[Abrir el PDF en una pestaña nueva](https://lorenalresusta.github.io/LM/xml/ficheros/tema02_xml_dtd.pdf)

> [!TIP]
> **Para recordar los símbolos:** `?` es la duda (quizá uno), `+` es sumar (al menos uno) y `*` lo admite todo (cero o los que sean). Son los mismos que en las expresiones regulares.

## 2. Consultas XPath {#t-02}

### Tema 3: Consultas XPath

Navegación de árboles XML, sintaxis de expresiones, selección de nodos y atributos, ejes, predicados y funciones principales.

[Tester XPath](https://www.freeformatter.com/xpath-tester.html) [Pantalla completa](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.pdf) [PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.pdf) [ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.odt)

[Abrir el PDF en una pestaña nueva](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath.pdf)

> [!TIP]
> **Construye la consulta por partes.** Prueba primero `//libro`, después `//libro[precio > 20]` y al final `//libro[precio > 20]/titulo`. Si en un paso no sale nada, ya sabes dónde está el fallo.

{{< practicaen "ud04-xml/ud04-practicas#p-03" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD4](/ud04-xml/ud04-juego/): quiz, parejas y caza de errores.
