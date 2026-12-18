+++
title = "2. Etiquetas Básicas y Estructura Mínima"
weight = 2
aliases = ["/html/archivos/02_etiquetasbasicas.html"]
+++

Un documento HTML es un archivo de texto plano estructurado mediante **{{< g "etiqueta" "etiquetas" >}} (tags)**. Estas etiquetas delimitan los contenidos, definen su jerarquía semántica y comunican al navegador cómo debe interpretar y renderizar la información.

## 1. Anatomía de una etiqueta HTML

La inmensa mayoría de elementos en HTML se componen de:

- **Etiqueta de apertura:** El nombre del elemento entre corchetes angulares, por ejemplo `<p>`.
- **Contenido:** El texto, imagen u otros elementos secundarios que van dentro.
- **Etiqueta de cierre:** Idéntica a la de apertura pero precedida de una barra inclinada: `</p>`.

\<p class="destacado"\> Aprender HTML semántico es el primer paso. \</p\> ↖ Etiqueta de apertura + Atributo Contenido del elemento Etiqueta de cierre ↗

> **Nota: Elementos vacíos (Void Elements)**
>
> Algunas etiquetas no tienen contenido textual ni etiqueta de cierre independiente. Se denominan elementos vacíos o auto-cerrados. Ejemplos habituales: `<meta>`, `<link>`, `<img>`, `<br>`, `<hr>` y `<input>`. En el estándar actual no es necesario añadirles la barra final de cierre (como `/>` de XHTML), aunque sigue siendo válida.

## 2. Plantilla mínima de un documento HTML5

Todo documento web profesional debe seguir una estructura estandarizada que garantiza su correcto procesamiento en motores de búsqueda, navegadores móviles y lectores de pantalla:

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Breve descripción para buscadores (SEO)">
    <title>Mi primera página web</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>

    <h1>Bienvenido al curso de LMSGI</h1>
    <p>Este es el contenido visible del documento.</p>

</body>
</html>
```

### Desglose de los elementos estructurales

| Elemento / Declaración       | Función y buenas prácticas                                                                                                                                                                                                                          |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `<!DOCTYPE html>`            | Informa al navegador de que el documento se procese bajo el estándar actual (**HTML Living Standard / HTML5**). Activa el modo de renderizado estándar (*Standards Mode*) evitando errores de compatibilidad antiguos (*Quirks Mode*).              |
| `<html lang="es">`           | Elemento raíz de toda la página. El atributo `lang` declara el idioma primario del contenido, esencial para que los lectores de pantalla utilicen la voz y pronunciación correctas y para la indexación geográfica en buscadores.                   |
| `<head>`                     | Contiene la **metainformación** del documento: juego de caracteres, viewport móvil, título, enlaces a hojas de estilo externas y scripts. Su contenido (salvo el título) **no se representa visualmente** en el lienzo de la página.                |
| `<meta charset="UTF-8">`     | Especifica la codificación universal **UTF-8**. Permite escribir directamente acentos, eñes y cualquier carácter internacional sin recurrir a códigos de escape.                                                                                    |
| `<meta name="viewport" ...>` | Imprescindible para el **diseño web adaptativo (Responsive Web Design)**. Le indica al navegador móvil que ajuste el ancho de la página a la pantalla del dispositivo (`width=device-width`) con una escala inicial del 100% (`initial-scale=1.0`). |
| `<title>`                    | Establece el nombre de la página que aparece en la pestaña del navegador, en los marcadores de favoritos y como enlace principal en los resultados de Google.                                                                                       |
| `<body>`                     | Aloja todos los contenidos que el usuario ve y experimenta: encabezados, párrafos, imágenes, tablas, enlaces, vídeos y formularios.                                                                                                                 |

##### Nota histórica: La simplificación del DOCTYPE

En las versiones anteriores (HTML 4.01 y XHTML 1.0), los documentos requerían declarar complejas **DTDs (Document Type Definitions)** con URLs externas kilométricas como `<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">` o `Strict`. El consorcio WHATWG y el {{< g "w3c" "W3C" >}} eliminaron toda esta complejidad con la llegada de {{< g "html5" "HTML5" >}}, adoptando el universal y directo `<!DOCTYPE html>`, que es reconocido y compatible con el 100% de los navegadores existentes.

## 3. Atributos: Parámetros clave-valor y booleanos

Los atributos proporcionan información adicional a las etiquetas y siempre se declaran dentro de la **etiqueta de apertura**:

- **Atributos estándar (Clave = "Valor"):** Asocian un valor entrecomillado a un parámetro. Por ejemplo, `href="index.html"` o `id="menu-principal"`.

- **Atributos booleanos:** Su sola presencia en la etiqueta activa la propiedad, sin necesidad de asignarles valor. Por ejemplo, en un {{< g "formulario" "formulario" >}}:

  ``` html
  <input type="text" name="nombre" required autofocus>
  <button type="submit" disabled>Enviar</button>
  ```

  Los atributos `required`, `autofocus` y `disabled` son booleanos nativos de HTML.

## 4. Codificación UTF-8 y Entidades de Caracteres

Antiguamente, cuando se utilizaban codificaciones limitadas como ASCII o ISO-8859-1, era obligatorio sustituir las letras con acento por códigos especiales (por ejemplo, escribir `&aacute;` para la *á* o `&ntilde;` para la *ñ*).

> **Consejo: Buenas prácticas con {{< g "unicode" "UTF-8" >}}**
>
> Al declarar `<meta charset="UTF-8">` y guardar tu archivo en formato UTF-8 (el valor por defecto en editores modernos como VS Code), **puedes y debes escribir las tildes, eñes, diéresis y emojis directamente con tu teclado**. El código resulta mucho más limpio, fácil de leer y editar.

### ¿Cuándo siguen siendo necesarias las entidades?

Las entidades de caracteres son indispensables en dos situaciones concretas:

1.  **Caracteres reservados por la sintaxis de HTML:** Si escribes `<` o `>` en un párrafo, el navegador creerá que estás abriendo una etiqueta. Debes sustituirlos por su entidad correspondiente.
2.  **Símbolos tipográficos o comerciales especiales:** Derechos de autor, marcas registradas o espacios indivisibles.

| Carácter  | Nombre de Entidad | Entidad Numérica | Uso habitual y descripción                                                                            |
|-----------|-------------------|------------------|-------------------------------------------------------------------------------------------------------|
| \<        | `&lt;`            | `&#60;`          | Menor que (*less than*). Obligatorio para mostrar código HTML como texto.                             |
| \>        | `&gt;`            | `&#62;`          | Mayor que (*greater than*). Cierre de etiqueta en ejemplos.                                           |
| &         | `&amp;`           | `&#38;`          | Ampersand o 'y'. Debe escaparse para no confundir al motor de análisis.                               |
| "         | `&quot;`          | `&#34;`          | Comillas dobles rectas (útil dentro de cadenas de atributos).                                         |
| '         | `&apos;`          | `&#39;`          | Comilla simple o apóstrofo.                                                                           |
| ©         | `&copy;`          | `&#169;`         | Símbolo de Copyright (pie de página de derechos reservados).                                          |
| ®         | `&reg;`           | `&#174;`         | Marca registrada (Registered trademark).                                                              |
| €         | `&euro;`          | `&#8364;`        | Símbolo oficial del Euro.                                                                             |
| (espacio) | `&nbsp;`          | `&#160;`         | Espacio de no separación (*Non-breaking space*). Evita saltos de línea indeseados entre dos palabras. |

## 5. Comentarios en el código fuente

Los comentarios permiten incluir explicaciones y recordatorios entre el código que **no se muestran en el navegador**:

``` html
<!-- Esto es un comentario de una sola línea -->

<!--
    Los comentarios también pueden ocupar
    múltiples líneas para documentar bloques
    complejos de nuestro código.
-->
```

------------------------------------------------------------------------

### Validación oficial del código HTML

El consorcio W3C mantiene el servicio gratuito **Nu Html Checker** en <https://validator.w3.org/nu/>.

Permite validar páginas introduciendo su dirección URL, subiendo el archivo o pegando el código fuente directamente. Un documento bien validado garantiza máxima compatibilidad, accesibilidad y rendimiento.

![HTML Válido W3C](../../html/imagenes/validhtml.png)
