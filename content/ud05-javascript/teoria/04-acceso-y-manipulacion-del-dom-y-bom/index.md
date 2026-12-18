+++
title = "4. Acceso y Manipulación del DOM y BOM"
weight = 4
aliases = ["/javascript/archivos/04_dom.html"]
+++

Interacción con el entorno del navegador (BOM: objeto window, temporizadores setTimeout y setInterval) y control programático de la página web ({{< g "dom" "DOM" >}}: árbol de nodos, selectores clásicos y modernos con querySelector/querySelectorAll, creación, clonación, inserción y borrado de elementos dinámicos, y manipulación en tiempo real de clases y estilos {{< g "css" "CSS" >}}).

## Introducción: BOM y DOM {#sec4-1}

{{< g "javascript" "JavaScript" >}} se ejecuta normalmente incrustado dentro de un navegador sobre una página web. Esta arquitectura le permite interactuar directamente con dos modelos de objetos fundamentales:

###### BOM (Browser Object Model)

Representa el entorno del navegador propiamente dicho: dimensiones de la pantalla, barra de direcciones URL, historial de navegación, alertas y temporizadores asíncronos. Su objeto raíz es `window`.

###### DOM (Document Object Model)

Representa la página HTML en sí como un árbol estructurado de nodos jerárquicos (etiquetas, atributos y textos). Permite inspeccionar, añadir, modificar o borrar elementos en caliente. Su objeto raíz es `document`.

## Elementos Principales del BOM (Objeto window) {#sec4-2}

El objeto global `window` engloba todas las APIs del navegador. De él cuelgan objetos especializados:

| Subobjeto   | Finalidad                                                 | Ejemplo de Código                                  |
|-------------|-----------------------------------------------------------|----------------------------------------------------|
| `screen`    | Dimensiones físicas y resolución de pantalla del usuario. | `console.log(screen.width + "x" + screen.height);` |
| `location`  | Consulta y redirección de la URL actual.                  | `location.href = "https://iessanvicente.com";`     |
| `history`   | Pila de navegación hacia adelante o hacia atrás.          | `history.back(); // Equivale al botón Atrás`       |
| `navigator` | Datos del navegador, idioma del sistema y capacidades.    | `console.log(navigator.userAgent);`                |
| `document`  | El contenido visual de la página web cargada.             | `document.title = "Nuevo Título";`                 |

## Temporizadores Asíncronos: setTimeout y setInterval {#sec4-2-1}

Una de las utilidades más prácticas del BOM es programar ejecuciones temporizadas en milisegundos (\$1 ext{ segundo} = 1000 ext{ ms}\$):

###### setTimeout (Ejecución Única)

Ejecuta la función indicada **una sola vez** tras el retardo:

``` javascript
setTimeout(() => {
    console.log("Pasaron 3 segundos");
}, 3000);
```

###### setInterval (Ejecución Periódica)

Repite la ejecución **indefinidamente** cada intervalo de tiempo:

``` javascript
let id = setInterval(() => {
    console.log(new Date());
}, 5000);
```

#### Cancelación de Temporizadores (clearTimeout / clearInterval)

Tanto `setTimeout` como `setInterval` devuelven un identificador numérico único (`id`). Para detenerlos, se utiliza `clearTimeout(id)` o `clearInterval(id)`:

``` javascript
// Inicia un reloj cada 5 segundos y lo cancela automáticamente tras 20 segundos:
let idReloj = setInterval(() => console.log(new Date()), 5000);
setTimeout(() => clearInterval(idReloj), 20000);
```

## Exploración del Árbol DOM {#sec4-3}

El DOM estructura la página como un árbol de nodos que podemos recorrer hacia arriba (padres), hacia abajo (hijos) o hacia los lados (hermanos):

| Propiedad / Método                         | Elemento Obtenido                                    |
|--------------------------------------------|------------------------------------------------------|
| `document.getElementById("miId")`          | El único elemento con dicho atributo `id`.           |
| `document.getElementsByClassName("clase")` | Colección HTMLCollection de elementos con esa clase. |
| `document.getElementsByTagName("p")`       | Colección HTMLCollection de todos los párrafos.      |
| `element.parentNode`                       | El nodo padre directo del elemento actual.           |
| `element.children`                         | Colección de elementos hijos inmediatos.             |
| `element.nextElementSibling`               | El siguiente elemento hermano en el mismo nivel.     |
| `element.textContent`                      | El texto plano puro del elemento (sin etiquetas).    |
| `element.innerHTML`                        | El contenido HTML interno (renderiza subetiquetas).  |

#### Ejercicio 4.1: Exploración Clásica del DOM

En `01_pruebaDOM_js.html`, a partir de un texto con enlaces distribuido en tres párrafos, mostrar mediante `alert()`:

1.  El número total de enlaces (`<a>`) existentes en toda la página.
2.  La dirección a la que apunta el primer enlace (propiedad `href`).
3.  El número de enlaces situados exclusivamente dentro del tercer párrafo (`id="p3"`).

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t4_01_pruebaDOM_js.html) [Ver Código Resuelto](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_1)

## Selectores Modernos: querySelector y querySelectorAll {#sec4-3-2}

Inspirados en la sintaxis de selectores CSS (popularizada por jQuery), los métodos `querySelector` y `querySelectorAll` ofrecen la forma más potente y versátil de localizar elementos:

``` javascript
// Devuelve el PRIMER elemento que encaje con el selector CSS:
let primerEnlace = document.querySelector("a");
let tarjeta = document.querySelector(".card");
let botonPrincipal = document.querySelector("#btnSubmit");
let parrafoAnidado = document.querySelector("div.contenido > p");

// Devuelve una NodeList estática con TODOS los elementos coincidentes:
let todosEnlaces = document.querySelectorAll("p a");

// NodeList admite directamente el método .forEach():
todosEnlaces.forEach(enlace => {
    console.log(enlace.href);
});
```

#### Ejercicio 4.2: Resolución con querySelector

Crear `02_pruebaDOM2_js.html` y resolver exactamente las mismas consultas del Ejercicio 4.1 utilizando exclusivamente `querySelector` y `querySelectorAll` con selectores CSS compuestos (por ejemplo `#p3 a`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t4_02_pruebaDOM2_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_2)

## Manipulación Dinámica: Crear, Insertar y Borrar Nodos {#sec4-3-3}

Para alterar el árbol visual en caliente sin recargar la página:

#### 1. Creación e Inserción de Elementos

El proceso estándar consta de cuatro pasos:

``` javascript
// 1. Crear el nuevo elemento en memoria:
let nuevoParrafo = document.createElement("p");

// 2. Asignarle contenido textual o HTML:
nuevoParrafo.textContent = "Este es un párrafo generado dinámicamente.";

// 3. Insertarlo al final del contenedor padre:
document.body.appendChild(nuevoParrafo);

// Alternativa: Insertar delante de otro nodo de referencia:
let referencia = document.getElementById("p3");
document.body.insertBefore(nuevoParrafo, referencia);
```

#### 2. Borrado de Nodos

Para eliminar un elemento se localiza su nodo padre y se invoca `removeChild`, o se llama directamente a `element.remove()` en navegadores modernos:

``` javascript
let elemento = document.getElementById("div1");
// Sintaxis tradicional:
elemento.parentNode.removeChild(elemento);

// Sintaxis moderna directa:
elemento.remove();
```

#### Ejercicio 4.3: Creación y Borrado con Botones

En `03_prueba_DOM_js.html`, añadir dos botones: *"Nuevo párrafo"* (ejecuta `nuevoParrafo()` que añade un `<p>` al final) y *"Borrar segundo párrafo"* (ejecuta `borrarSegundoParrafo()`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t4_03_pruebaDOM2_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_3)

#### Ejercicio 4.4: Modificación de Estilos CSS

En `04_pruebaDOM.html`, modificar los estilos en caliente mediante JavaScript: cambiar el fondo del primer párrafo a color amarillo (`style.backgroundColor = "yellow"`) y ocultar el segundo párrafo (`style.display = "none"`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t4_04_pruebaDOM2_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_4)

## Manipulación de Atributos y Estilos CSS {#sec4-3-4}

Para alterar propiedades CSS, accedemos al objeto `element.style`. Las propiedades que en CSS llevan guion (kebab-case como `background-color`) se escriben en JavaScript en camelCase (`backgroundColor`):

``` javascript
let caja = document.getElementById("caja");
caja.style.width = "50%";
caja.style.backgroundColor = "#ffc107";
caja.style.display = "block";
```

#### Manipulación de Clases CSS con classList

La mejor práctica no es inyectar estilos inline, sino alternar clases predefinidas mediante la API `classList`:

``` javascript
// Métodos de classList:
caja.classList.add("alert", "alert-success");  // Añade clases
caja.classList.remove("d-none");                 // Elimina una clase
caja.classList.toggle("activo");                 // Conmuta la clase
let tiene = caja.classList.contains("activo");  // Comprueba si existe
```

## Boletín Oficial de Ejercicios del Tema 4 (6 Ejercicios) {#sec-ejercicios}

[Catálogo Global](../../ud05-javascript/practicas/07-ejercicios-practicos-de-javascript/)

Ejercicios interactivos del Tema 4 para completar:

Ejercicio 4.5

Mostrar texto completo oculto ("Seguir leyendo...") al pulsar sobre un enlace y ocultar el propio enlace mediante `muestra()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t4_05_pruebaDOM_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_5) Ejercicio 4.6

Añadir dinámicamente nuevos elementos `<li>` numerados a una lista existente cada vez que se pulsa un botón con la función `anyade()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t4_06_pruebaDOM_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_6)

###### En esta página

[Ver PDF Original](../../javascript/material/t4_dom.pdf)

{{< animacion titulo="El DOM: la página como un árbol" alto="290" >}}
nodos:
  - {id: html, x: 320, y: 32, t: "html", w: 90, h: 34, c: 1}
  - {id: head, x: 190, y: 92, t: "head", w: 90, h: 34, c: 4}
  - {id: body, x: 450, y: 92, t: "body", w: 90, h: 34, c: 4}
  - {id: ttl, x: 190, y: 152, t: "title", w: 90, h: 34, c: 5}
  - {id: h1, x: 370, y: 152, t: "h1", w: 80, h: 34, c: 5}
  - {id: p, x: 530, y: 152, t: "p", w: 80, h: 34, c: 5}
  - {id: tx, x: 530, y: 212, t: "\"Hola\"", forma: etiqueta, w: 110, h: 28, c: 6}
  - {id: cod, x: 320, y: 262, t: "", forma: etiqueta, w: 620, h: 28, c: 3}
flechas:
  - {id: f1, de: html, a: head, sin: true}
  - {id: f2, de: html, a: body, sin: true}
  - {id: f3, de: head, a: ttl, sin: true}
  - {id: f4, de: body, a: h1, sin: true}
  - {id: f5, de: body, a: p, sin: true}
  - {id: f6, de: p, a: tx, sin: true}
pasos:
  - texto: "El navegador convierte el HTML en un **árbol de nodos** llamado DOM. La raíz es `html`."
    mostrar: [html]
    resaltar: [html]
  - texto: "Cada etiqueta es un nodo **hijo** de la que la contiene: `head` y `body` cuelgan de `html`."
    mostrar: [head, body, f1, f2]
  - texto: "Y así hacia abajo: `title` dentro de `head`; `h1` y `p` dentro de `body`. El texto también es un nodo."
    mostrar: [ttl, h1, p, tx, f3, f4, f5, f6]
  - texto: "JavaScript **busca** un nodo del árbol con `document.querySelector(\"p\")`."
    mostrar: [cod]
    cambiar: {cod: "let nodo = document.querySelector(\"p\");"}
    resaltar: [p]
  - texto: "Al modificar el nodo, **la página cambia al momento**, sin recargarla: `nodo.textContent = \"Adiós\"`."
    cambiar: {cod: "nodo.textContent = \"Adiós\";", tx: "\"Adiós\""}
    resaltar: [tx]
{{< /animacion >}}
