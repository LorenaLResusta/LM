+++
title = "5. Gestión de Eventos en JavaScript"
weight = 5
aliases = ["/javascript/archivos/05_eventos.html"]
+++

Programación reactiva en el cliente: tipos de {{< g "evento" "eventos" >}} (ratón, teclado, {{< g "formulario" "formulario" >}}, carga de ventana), las 4 estrategias de manejadores (atributos inline, funciones HTML, propiedades {{< g "dom" "DOM" >}} y escuchadores addEventListener), el modelo de propagación jerárquica (Bubbling vs Capturing), el objeto event (coordenadas, teclas modificadoras, preventDefault, stopPropagation), la API Drag and Drop y la encapsulación modular con IIFE.

## Eventos y Programación Tradicional {#sec5-1}

Los programas tradicionales ejecutan una secuencia estricta de instrucciones una tras otra de principio a fin. En el desarrollo web, las aplicaciones necesitan reaccionar en tiempo real a las acciones impredecibles del usuario (hacer clic, arrastrar, mover el ratón, teclear) o a cambios de estado del documento (finalización de carga, redimensionamiento).

Este paradigma se denomina **programación dirigida por eventos (event-driven programming)**. Un evento es una notificación emitida por el navegador a la que podemos suscribir una función manejadora (*event handler* o *listener*) para que ejecute una respuesta inmediata.

## Principales Familias de Eventos {#sec5-2}

A continuación se clasifican los eventos nativos más relevantes según su ámbito:

| Categoría           | Nombre del Evento           | Momento en que se Dispara                                                               |
|---------------------|-----------------------------|-----------------------------------------------------------------------------------------|
| Ventana / Documento | `load`                      | El documento HTML, imágenes y hojas de estilo han terminado de cargarse por completo.   |
|                     | `beforeunload` / `unload`   | Se produce antes o durante el cierre o navegación fuera de la pestaña actual.           |
|                     | `resize` / `scroll`         | Se modifica el tamaño de la ventana o se realiza desplazamiento en la vista.            |
| Teclado             | `keydown`                   | El usuario presiona una tecla (se repite si se mantiene pulsada).                       |
|                     | `keyup`                     | El usuario suelta la tecla previamente pulsada.                                         |
|                     | `keypress`                  | Combinación de pulsar y soltar (*deprecated*, se desaconseja en favor de `keydown`).    |
| Ratón (Mouse)       | `click` / `dblclick`        | Pulsación simple o doble clic sobre cualquier elemento.                                 |
|                     | `mousedown` / `mouseup`     | Se aprieta o se libera cualquier botón del ratón.                                       |
|                     | `mouseenter` / `mouseleave` | El puntero entra o sale de la superficie de un elemento delimitado.                     |
|                     | `mousemove`                 | El ratón se desplaza continuamente sobre el elemento.                                   |
| Formularios         | `focus` / `blur`            | Un control interactivo (input, select) recibe o pierde el foco.                         |
|                     | `change` / `input`          | El valor del campo cambia tras perder el foco (`change`) o en cada pulsación (`input`). |
|                     | `submit` / `reset`          | Se solicita el envío o el restablecimiento de los campos de un `<form>`.                |

## Estrategias para Vincular Manejadores de Eventos {#sec5-3}

A lo largo de la historia de {{< g "javascript" "JavaScript" >}} se han utilizado cuatro métodos para asociar código a un evento:

###### 1. Atributo HTML Directo

Código incrustado en el HTML. *Muy desaconsejado* por ensuciar el marcado:

``` html
<button onclick="alert('Hola');">Pulsar</button>
```

###### 2. Atributo HTML llamando a Función

Separa la función pero sigue ensuciando el HTML con atributos `on...`:

``` html
<div onmouseenter="cambiar(this)">...</div>
```

###### 3. Propiedad del Objeto DOM

HTML limpio, pero solo admite **un único manejador** (el último asignado sobreescribe al anterior):

``` javascript
let btn = document.getElementById("btn1");
btn.onclick = function() { ... };
```

###### 4. Escuchadores con addEventListener (Estándar Profesional)

Permite múltiples escuchadores independientes sobre un mismo evento, separar capas y definir fases:

``` javascript
btn.addEventListener('click', function(e) {
    this.classList.toggle("activo");
});
```

#### Ejercicio 5.1: Hover Dinámico en Imágenes

En `01_eventos_imagenes_js.html`, tres imágenes de 100x100px. Al entrar con el ratón (`mouseenter`) escalar a 200x200px con borde rojo de 3px, restableciendo el tamaño al salir (`mouseleave`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_01_eventos_imagenes_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_1)

#### Ejercicio 5.2: Foco y Desenfoque en Formularios

En `02_eventos_form_js.html`, al entrar en un input (`focus`) pintar el fondo de amarillo; al salir (`blur`), si está vacío pintarlo de rojo y si contiene texto dejarlo en blanco.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_02_eventos_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_2)

## Propagación Jerárquica: Bubbling vs Capturing {#sec5-4-1}

Dado que los elementos del DOM están anidados unos dentro de otros (por ejemplo: `<div> > <p> > <img>`), cuando se pulsa sobre la imagen el evento se propaga por toda la jerarquía de ancestros:

###### Bubbling (Burbujeo - Por Defecto)

El evento sube como una burbuja desde el elemento **más específico** (la imagen) hacia el contenedor más general (`p` y luego `div`):

``` javascript
elem.addEventListener("click", fn); // 3er parámetro false
```

###### Capturing (Captura)

El evento baja desde el ancestro **más general** hacia el objetivo concreto, activando el 3er parámetro en `true`:

``` javascript
elem.addEventListener("click", fn, true);
```

#### Ejercicio 5.3: Demostración de Bubbling y Capturing

En `03_bubbling_capturing_js.html`, diseñar un contenedor con un párrafo y una imagen anidados. Comprobar cómo se disparan los mensajes en orden de burbujeo (hijo a padre) o en orden de captura (padre a hijo).

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t5_03_bubbling_capturing_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_3)

## El Objeto Event (Información de la Interacción) {#sec5-4-2}

Toda función manejadora recibe automáticamente como primer argumento el **objeto Event** (habitualmente nombrado `e` o `event`), que contiene las propiedades físicas y temporales del evento ocurrido:

| Propiedad / Método                      | Información que Proporciona                                                                 |
|-----------------------------------------|---------------------------------------------------------------------------------------------|
| `e.clientX` / `e.clientY`               | Coordenadas relativas a la ventana del navegador.                                           |
| `e.pageX` / `e.pageY`                   | Coordenadas absolutas respecto al documento entero (incluyendo scroll).                     |
| `e.target`                              | El elemento exacto del DOM donde se originó el clic o evento.                               |
| `e.key` / `e.code`                      | Carácter tecleado y código físico de la tecla pulsada.                                      |
| `e.altKey` / `e.ctrlKey` / `e.shiftKey` | Booleanos que indican si se mantenía pulsada dicha tecla modificadora.                      |
| `e.preventDefault()`                    | **Anula la acción por defecto** (ej. evita que un enlace navegue o un formulario recargue). |
| `e.stopPropagation()`                   | **Detiene la propagación** del evento por el árbol de ancestros.                            |

#### Ejercicio 5.4: Inspector en Vivo de Posición y Teclas

En `04_info_eventos_js.html`, capturar las coordenadas de ratón en tiempo real al hacer clic y mostrar el código de las teclas pulsadas en el teclado, indicando si se pulsaba simultáneamente Ctrl o Shift.

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t5_04_info_eventos_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_4)

## API Nativa de Arrastrar y Soltar (Drag & Drop) {#sec5-4-3}

{{< g "html5" "HTML5" >}} y JavaScript proporcionan una API nativa para arrastrar elementos en la pantalla sin librerías externas:

1.  El elemento arrastrable debe tener el atributo `draggable="true"`.
2.  En el evento `dragstart`, guardamos el identificador del elemento en `e.dataTransfer.setData("id", e.target.id)`.
3.  En el contenedor de destino, escuchamos `dragover` y llamamos a `e.preventDefault()` para permitir soltar.
4.  En el evento `drop`, recuperamos el dato con `e.dataTransfer.getData("id")` y añadimos el nodo con `appendChild`.

#### Ejercicio 5.5: Juego de Arrastrar Logos de Navegadores

En `05_drag_drop_js.html`, arrastrar los iconos de navegadores (Chrome, Firefox, Safari, Edge) a sus casillas correspondientes y comprobar aciertos con un botón.

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t5_05_drag_drop_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_5)

## Encapsulación de Código y Patrón IIFE {#sec5-4-4}

Para evitar contaminar el ámbito global de `window` y prevenir colisiones de nombres con otras librerías, los desarrolladores encapsulan sus scripts mediante una **IIFE (Immediately Invoked Function Expression)**:

``` javascript
(function() {
    // Todas las variables y funciones definidas aquí son 100% privadas:
    let contadorPrivado = 0;
    document.getElementById("btn").addEventListener("click", () => {
        contadorPrivado++;
        console.log(contadorPrivado);
    });
})(); // Se auto-ejecuta de inmediato
```

#### Ejercicio 5.6: Encapsulación con IIFE

En `06_info_eventos_iife_js.html`, aislar todo el código del Ejercicio 5.4 dentro de una función autoejecutable IIFE para blindar el ámbito global.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_06_info_eventos_iife_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_6)

#### Ejercicio 5.7: Acordeón Plegable con Enlaces

En `07_eventos_js.html`, alternar la visibilidad de bloques de texto (mostrar/ocultar) al hacer clic repetidamente sobre sus respectivos enlaces.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_07_eventos_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_7)

## Boletín Oficial de Ejercicios del Tema 5 (7 Ejercicios) {#sec-ejercicios}

[Catálogo Global](../../ud05-javascript/practicas/07-ejercicios-practicos-de-javascript/)

Colección oficial de ejercicios sobre interactividad, propagación, inspección de eventos y Drag and Drop:

Ejercicio 5.1

Hover dinámico: escalar imágenes al entrar el ratón (`mouseenter`) y restablecerlas al salir (`mouseleave`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_01_eventos_imagenes_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_1) Ejercicio 5.2

Eventos `focus` y `blur`: alternar colores de fondo según si el usuario rellena o deja vacío el control.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_02_eventos_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_2) Ejercicio 5.3

Demostración de propagación jerárquica: comparar el orden de eventos en fase de burbujeo vs captura.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_03_bubbling_capturing_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_3) Ejercicio 5.4

Inspección del objeto Event: mostrar coordenadas X/Y del ratón y código de caracteres tecleados.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_04_info_eventos_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_4) Ejercicio 5.5

API Drag and Drop: arrastrar y soltar iconos de navegadores en sus casillas destino comprobando aciertos.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_05_drag_drop_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_5) Ejercicio 5.6

Encapsulación con funciones autoejecutables (IIFE) para blindar el ámbito local y evitar colisiones.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_06_info_eventos_iife_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_6) Ejercicio 5.7

Acordeón de contenidos interactivo: alternar visibilidad (mostrar/ocultar) al pulsar repetidamente sobre enlaces de sección.

[Probar](../../javascript/material/ejercicios/aprendizaje/t5_07_eventos_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_7)

###### En esta página

[Ver PDF Original](../../javascript/material/t5_eventos.pdf)
