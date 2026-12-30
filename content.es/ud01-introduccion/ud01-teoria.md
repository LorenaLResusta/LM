---
title: "UD1 · Teoría"
weight: 1
bookToc: true
aliases: ["/introduccion/index.html"]
---

# UD1 · Introducción a los lenguajes de marcas

Codificación de la información (datos binarios, ASCII y {{< g "unicode" "Unicode" >}}), evolución histórica y clasificación de los {{< g "lenguajemarcas" "lenguajes de marcas" >}}, organismos de estandarización (ISO y {{< g "w3c" "W3C" >}}) y visión general de HTML, XML, XHTML y {{< g "ajax" "JSON" >}}.

## Codificación de la Información {#sec-codificacion}

### 1.1 Datos Binarios {#sec-binarios}

Cualquier dato que no sea texto se considera **dato binario**. Por ejemplo: música, vídeo, imagen, un archivo Excel, un programa, etc.

La forma de codificar ese tipo de datos a su forma binaria es muy variable. Por ejemplo, en el caso de las imágenes cada punto (píxel) de la imagen se codifica utilizando su nivel de rojo, verde y azul. De modo que una sola imagen produce millones de dígitos binarios.

{{< ilustra id="ud01-pixel" alt="Una imagen ampliada hasta ver sus píxeles. Un píxel naranja se guarda como tres números: rojo 255, verde 140 y azul 0, y cada número como ocho bits." pie="Un píxel, tres números, 24 bits. Una foto tiene millones de píxeles." >}}

En cualquier caso, sea cual sea la información que estamos codificando en binario, para poder acceder a dicha información el ordenador necesita el software que sepa cómo decodificar la misma, es decir, saber qué significa cada dígito binario para traducirlo a una forma más humana. Eso solo es posible utilizando el mismo software con el que se codificó o bien otro software capaz de entender la información codificada.

> [!NOTE]
> **Ideas clave**
>
> - En un ordenador toda la información está en binario.
> - Existen muchas codificaciones posibles para las imágenes (RGB) y otros archivos.
> - Para acceder a esta información se necesitará conocer el software que la decodifique.

### 1.2 Datos tipo texto {#sec-texto}

El texto es quizá la forma más humana de representar información. Antes de la llegada del ordenador, la información se transmitía mediante documentos o libros en papel. Esa forma de transmitir es milenaria y sigue siendo la forma más habitual de transmitir información entre humanos; incluso con la tecnología actual, aplicaciones como Twitter o WhatsApp siguen usando el texto como formato fundamental para transmitir información.

En cuanto apareció la informática como una ciencia digital, apareció también el problema de cómo codificar texto en forma de dígitos binarios para hacerlo representable en el ordenador. La forma habitual ha sido codificar cada carácter en una serie de números binarios, de modo que, por ejemplo, el carácter `A` se codifica como `01000001` y la `B` como `01000010`.

El problema surgió por la falta de estandarización: la letra `A` se podía codificar de forma distinta en diferentes ordenadores y así nos encontrábamos con un problema al querer pasar datos de un ordenador a otro. Poco a poco aparecieron estándares para intentar que todo el hardware y software codificara los caracteres igual.

El problema de la codificación de texto que hacía incompatibles los documentos de texto entre diferentes sistemas se redujo cuando se ideó en **1967** un código estándar por parte de la Agencia de Estándares Norteamericana (**ANSI**), dicho código es el llamado **ASCII** (*American Standard Code for Information Interchange*, código estándar americano para el intercambio de información). El código utiliza el alfabeto inglés (que utiliza caracteres latinos) y para codificar todos los posibles caracteres necesarios para escribir en inglés se ideó un sistema de **7 bits** (con 7 bits se pueden representar **128 símbolos**, suficientes para todas las letras del alfabeto inglés, en minúsculas y mayúsculas, caracteres de puntuación, símbolos especiales e incluso símbolos de control).

El código ASCII es el siguiente:

<figure>
<img src="../../introduccion/img/tabla_ascii.png" alt="Tabla de caracteres ASCII de control e imprimibles" />
<figcaption>Tabla estándar ASCII de 7 bits (caracteres de control 0–31 y 127, y caracteres imprimibles 32–126).</figcaption>
</figure>

#### Código ASCII

Creado en **1967**. Utiliza **7 bits** para representar **128 símbolos**: alfabeto inglés, dígitos, signos de puntuación y caracteres especiales/de control.

#### ASCII extendido

Utiliza **8 bits** (256 símbolos): los 128 símbolos del ASCII original más otros 128 para símbolos de otros idiomas (como tildes o la `ñ`).

#### UNICODE

Consigue incluir todos los caracteres de todas las lenguas mediante distintos formatos de codificación:

- **UTF-8:** utiliza 8 bits (1 byte) para ASCII e ISO-8859-1, 2 bytes para cirílico, griego, etc., 3 bytes para chino o japonés y 4 bytes para símbolos especiales.
- **UTF-16:** utiliza 2 bytes para los dos primeros grupos anteriores (ASCII, ISO-8859-1, cirílico, griego, etc.), 3 bytes para chino o japonés y 4 para el resto.
- **UTF-32:** utiliza 4 bytes para todos los sistemas. Es más sencillo de gestionar, aunque ocupa más espacio, por lo que apenas se utiliza.

> [!TIP]
> **¿Te salen símbolos como «Ã±» en lugar de «ñ»?** El fichero se guardó con una codificación y se está leyendo con otra. Guarda siempre en **UTF-8**; en VS Code lo ves abajo a la derecha.

## Lenguajes de marcas {#sec-lenguajes-marcas}

Las anotaciones incluidas en los documentos de texto han dado lugar a los lenguajes de marcas.

### 2.1 Introducción Histórica {#sec-historia}

**Procesadores de texto:** Primer software en añadir marcas para dar información extra al texto plano. **Charles Goldfarb:** Padre de los lenguajes de marcas. Ayudó a realizar el GML de IBM e ideó posteriormente el SGML. **TeX y LaTeX:** En los 70, Donald Knuth crea TeX para documentos científicos (unos 300 comandos). Leslie Lamport define LaTeX como evolución de TeX. **PostScript:** John Warnock lo inicia en 1976 y en 1985 funda Adobe, donde lo desarrolla. **SGML:** Versión de GML. Estándar de documentos de texto con {{< g "etiqueta" "etiquetas" >}} de marcado. Padre del XML y base del HTML. **RTF (Rich Text Format):** Creado por Microsoft en 1987. WordPad lo utiliza como formato nativo; produce documentos de texto que incluyen anotaciones de formato. **HTML:** Creado por Tim Berners-Lee a partir del SGML. Su éxito radica en el de Internet; aparecen los navegadores para mostrar formatos más avanzados y visuales. **XML:** En 1998 el W3C (*World Wide Web Consortium*) publica el XML (*eXtensible Markup Language*). Más sencillo que SGML y más potente que HTML, creado para el intercambio de información.

#### Ejemplo de código LaTeX

``` html
\documentclass[12pt]{article}
\usepackage{amsmath}
\title{\Ejemplo}
\begin{document}
Este es el texto ejemplo de \LaTeX{}
Con datos en \emph{cursiva} o \textbf{negrita}.
Ejemplo de f\'ormula
\begin{align}
E &= mc^2
\end{align}
\end{document}
```

Que con un traductor daría lugar al siguiente resultado:

<figure>
<img src="../../introduccion/img/ejemplo_latex.png" alt="Resultado renderizado del ejemplo de código LaTeX con la fórmula E = mc^2" />
</figure>

#### Ejemplo de PostScript

``` html
%!PS
/Courier             % Elige el tipo de letra
20 selectfont        % Establece el tamaño de la letra y
                     % la toma como el tipo de letra en uso
72 500 moveto        % Coloca el cursor en las coordenadas
                     % 72, 500 (contando los píxeles desde
                     % la esquina izquierda de la página)
(Hola mundo!) show   % Escribe el texto entre paréntesis,
showpage             % Imprime el resultado
```

### 2.2 Tipos de Lenguajes de marcas {#sec-tipos}

#### Orientados a la presentación

Al texto se añaden marcas que indican cómo presentarlo visualmente.

Procesadores de texto y HTML

#### Orientados a la descripción

Las marcas dan significado al texto pero no indican cómo presentarlo (por ejemplo, si el texto es un nombre o una matrícula de coche). Ideales para almacenar datos.

SGML y XML

#### Orientados a procedimientos

Las marcas se interpretan como órdenes. El archivo contiene instrucciones a realizar con el texto.

LaTeX o PostScript

### 2.3 Organizaciones Desarrolladoras de Lenguajes de Marcas {#sec-organizaciones}

#### Organización Internacional para la Estandarización

- Se crea en **1947**, agrupa a 163 países y tiene su sede en Ginebra.
- Sus normas son voluntarias y no obligatorias.
- En **1986** publica **SGML** (*Standard Generalized Markup Language*).

#### World Wide Web Consortium

- Se crea en **1994** por **Tim Berners-Lee**.
- Función: tutelar el crecimiento y organización de la web.
- Normalizó el **HTML**.
- En **1998** aparece **XML**.

## HTML (HyperText Markup Language) {#sec-html}

**Tim Berners-Lee** utilizó SGML para definir un nuevo lenguaje de etiquetas que llamó *HyperText Markup Language* (lenguaje de marcado de hipertexto) para crear documentos transportables a través de Internet en los que fuera posible el **hipertexto**; es decir, que determinadas palabras marcadas de forma especial permitieran abrir un documento relacionado con ellas.

A pesar de tardar en ser aceptado, HTML fue un éxito rotundo y la causa indudable del éxito de Internet. Hoy en día casi todo en Internet se ve a través de documentos HTML, que popularmente se denominan páginas web.

### 3.1 Etiquetas y Atributos {#sec-etiquetas}

#### Etiqueta

Texto entre `< >`. Existen etiquetas de inicio y de fin.

**Ejemplo:** `<head>`, `</head>`; `<h1>`, `</h1>`; `<p>`, `</p>`

#### Atributo

Par **nombre-valor** dentro de la etiqueta de inicio.

**Ejemplo:** `<a href="http://www.google.es">enlace a google</a>`

#### Ejemplo de documento HTML

``` html
<html>
  <head>
    <meta http-equiv="Content-Type" content="text/html; charset=utf-8"></meta>
  </head>
  <body>
    <h1>Encabezado de nivel 1.</h1>
    <a href="http://www.google.es">Texto del enlace</a> <!-- esto es un comentario -->
  </body>
</html>
```

Produce la siguiente visualización en el navegador:

Vista previa del navegador

Encabezado de nivel 1.

[Texto del enlace](https://www.google.es)

## XML (Extensible Markup Language) {#sec-xml}

En el 2000 aparece el **XML** (*Extensible Markup Language*) como complemento al HTML. XML y HTML son lenguajes muy diferentes: su función principal es ayudarnos a organizar contenidos y eso hace que los documentos XML sean portables hacia diferentes tipos de aplicaciones.

Aunque ambos se basan en el SGML, cada uno ha sido diseñado para cumplir distintas funciones: el **XML** sirve para estructurar información de cualquier tipo, mientras que el **HTML** sirve para estructurar el contenido de texto de un documento web y su metainformación y presentarla a través de un navegador.

### Ejemplo de XML

``` html
<biblioteca>
    <libro>
        <titulo>El juego de Ender</titulo>
        <autor>Orson Scott Card</autor>
        <paginas>325</paginas>
    </libro>
    <libro>
        <titulo>La tabla de Flandes</titulo>
        <autor nacimiento="1951">Arturo Pérez Reverte</autor>
        <paginas>384</paginas>
    </libro>
</biblioteca>
```

> [!WARNING]
> **Error típico:** en XML `<Titulo>` y `<titulo>` son etiquetas distintas. HTML perdona muchos descuidos; XML, ninguno.

## XHTML (Extensible HyperText Markup Language) {#sec-xhtml}

*Extensible HyperText Markup Language* fue diseñado para extender HTML y permitir la compatibilidad con nuevos formatos de datos como vídeos, imágenes o lenguajes de scripting. A finales de **2009** se interrumpe el trabajo sobre la versión 2.0 porque el Grupo de Trabajo de Tecnología de Aplicación de Hipertexto Web (**WHATWG**) estaba trabajando en **{{< g "html5" "HTML5" >}}** al mismo tiempo, y este último fue el estándar que al final prevaleció. Sin embargo, HTML5 ya no es una aplicación de SGML, sino un lenguaje generalizado compatible con las versiones anteriores.

## JSON (JavaScript Object Notation) {#sec-json}

Se trata de una notación de datos procedente del lenguaje {{< g "javascript" "JavaScript" >}} estándar (concretamente **ECMAScript** de 1999). En el año 2002 se le daba soporte desde muchos de los navegadores y su fama ha sido tal que ahora se ha convertido en una notación independiente de JavaScript que compite claramente con XML.

Se trata de una notación que realmente no se considera lenguaje de marcas, ya que no hay diferencia en el texto a través de etiquetas, sino que se basa en que el texto se divide en **dato** y **metadato**. De modo que el símbolo de los dos puntos (`:`) separa el metadato del dato. Por otro lado, los símbolos de llave (`{ }`) y corchete (`[ ]`) permiten agrupar de manera correcta los datos.

### Ejemplo de JSON

``` html
{
    "nombre": "Jorge",
    "apellido1": "Sánchez",
    "dirección": {
        "calle": "C/ Falsa nº 0",
        "localidad": "Palencia",
        "código Postal": "34001",
        "país": "España"
    },
    "teléfonos": [
        {
            "tipo": "fijo",
            "número": "999 999 999"
        },
        {
            "tipo": "móvil",
            "number": "666 666 666"
        }
    ]
}
```

{{< ilustra id="ud01-json-xml" alt="El mismo dato, una alumna llamada Ana de 19 años, escrito en XML con etiquetas de apertura y cierre y en JSON con parejas de clave y valor." pie="El mismo dato en los dos formatos: etiquetas que se abren y se cierran, o parejas clave y valor." >}}

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/tema1_introduccion_lm.pdf) [Descargar ODT](https://lorenalresusta.github.io/LM/tema1_introduccion_lm.odt)

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD1](/ud01-introduccion/ud01-juego/): quiz, parejas y caza de errores.
