+++
title = "7. Ejercicios Prácticos de JavaScript"
weight = 7
aliases = ["/javascript/archivos/07_ejercicios.html"]
+++

{{< repasa "ud05-javascript/teoria/01-introduccion-y-programacion-basica" "ud05-javascript/teoria/02-funciones-y-modularidad" "ud05-javascript/teoria/03-gestion-de-arrays-y-datos-complejos" "ud05-javascript/teoria/04-acceso-y-manipulacion-del-dom-y-bom" "ud05-javascript/teoria/05-gestion-de-eventos-en-javascript" "ud05-javascript/teoria/06-validacion-de-formularios-en-el-cliente" >}}

Boletín con 43 retos estructurados por temas, con enunciados y código base

## Boletín Oficial de Retos Prácticos

Colección de 43 ejercicios progresivos para afianzar algoritmos, manipulación del {{< g "dom" "DOM" >}}, interactividad por {{< g "evento" "eventos" >}} y validación.

[Ver Versión Resuelta](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/)

#### Primer script con mensajes sucesivos y caracteres especiales {#ej_1_1}

Modificar el script inicial para que muestre sucesivamente dos mensajes de alerta emergentes: primero 'Hola Mundo!' y a continuación 'Soy el primer script', incluyendo comentarios explicativos y caracteres especiales.

Ejemplo / Pauta de Código: `t1_01.html`

``` javascript
// t1_01.js
alert("¡Hola Mundo!");
alert("Soy el primer script con caracteres: 'comillas' y \"dobles\"");
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_1)

#### Escape de comillas simples y dobles en variables {#ej_1_2}

Crear un documento HTML y script que almacene en una variable llamada 'mensaje' un texto que combine comillas simples y dobles escapadas mediante la barra invertida (\\ y saltos de línea (\n).

Ejemplo / Pauta de Código: `t1_02_comillas_j2.html`

``` javascript
let mensaje = "Hola Mundo!\nQué fácil es incluir 'comillas simples'\ny \"comillas dobles\"";
alert(mensaje);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_2)

#### Operaciones aritméticas con entrada de datos vía prompt {#ej_1_3}

Pedir al usuario dos números mediante prompt(), convertirlos a tipo numérico con Number() o parseFloat() y calcular y mostrar por pantalla o alerta la suma, resta, producto y división.

Ejemplo / Pauta de Código: `t1_03_Operaciones_js.html`

``` javascript
let n1 = Number(prompt("Introduce el primer número:"));
let n2 = Number(prompt("Introduce el segundo número:"));
console.log(`Suma: ${n1 + n2}, Resta: ${n1 - n2}, Producto: ${n1 * n2}, División: ${n1 / n2}`);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_3)

#### Suma acumulada de 1 a N con bucle {#ej_1_4}

Pedir un número entero positivo N al usuario y, mediante un bucle for o while, calcular la suma acumulada de todos los números del 1 al N (1 + 2 + ... + N).

Ejemplo / Pauta de Código: `t1_04_sumaAcumulada_js.html`

``` javascript
let n = parseInt(prompt("Introduce un entero positivo:"), 10);
let suma = 0;
for (let i = 1; i <= n; i++) { suma += i; }
alert(`La suma acumulada de 1 a ${n} es: ${suma}`);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_4)

#### Suma acumulada indefinida hasta introducir 0 {#ej_1_5}

Solicitar números sucesivamente al usuario mediante un bucle while y acumular su suma total hasta que el usuario introduzca un 0 o cancele el cuadro de diálogo.

Ejemplo / Pauta de Código: `t1_05_sumaAcumulada2_js.html`

``` javascript
let total = 0, num;
do {
    num = Number(prompt("Introduce un número (0 para finalizar):"));
    if (!isNaN(num)) total += num;
} while (num !== 0);
alert("Total acumulado: " + total);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_5)

#### Cálculo del factorial de un número entero {#ej_1_6}

Calcular el factorial de un número N entero (N! = 1 \* 2 \* ... \* N). Validar que sea mayor o igual a 0 y mostrar el resultado en consola o alerta.

Ejemplo / Pauta de Código: `t1_06_factorial_js.html`

``` javascript
let num = parseInt(prompt("Introduce un número entero para calcular su factorial:"), 10);
let factorial = 1;
for (let i = 1; i <= num; i++) { factorial *= i; }
alert(`El factorial de ${num} es: ${factorial}`);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_1_6)

#### Funciones aritméticas básicas con parámetros y retorno {#ej_2_1}

Definir cuatro funciones independientes (sumar, restar, multiplicar, dividir) que reciban dos números como parámetros y devuelvan el resultado mediante return.

Ejemplo / Pauta de Código: `t2_01_operaciones_funcion_js.html`

``` javascript
function sumar(a, b) { return a + b; }
function restar(a, b) { return a - b; }
function multiplicar(a, b) { return a * b; }
function dividir(a, b) { return b !== 0 ? a / b : "Error: división por cero"; }
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_1)

#### Cálculo de precio con IVA y parámetro por defecto {#ej_2_2}

Crear una función 'calcularPrecio' que reciba el precio base y el porcentaje de IVA (con valor por defecto 21%) y devuelva el precio total con impuestos incluidos.

Ejemplo / Pauta de Código: `t2_02_calcular_precio_js.html`

``` javascript
function calcularPrecio(base, iva = 0.21) {
    return base + (base * iva);
}
console.log(calcularPrecio(100)); // 121
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_2)

#### Generador de tabla de multiplicar en HTML {#ej_2_3}

Crear una función que reciba un número entero y genere dinámicamente una tabla HTML formateada con las 10 líneas de su tabla de multiplicar.

Ejemplo / Pauta de Código: `t2_03_tabla_multiplicar_js.html`

``` javascript
function generarTablaMultiplicar(n) {
    let html = "<table class='table table-bordered'>";
    for (let i = 1; i <= 10; i++) {
        html += `<tr><td>${n} x ${i}</td><td>${n * i}</td></tr>`;
    }
    return html + "</table>";
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_3)

#### Manipulación de cadenas de texto (Strings) {#ej_2_4}

Implementar funciones para analizar textos: contar longitud, convertir a mayúsculas/minúsculas, extraer iniciales y buscar subcadenas.

Ejemplo / Pauta de Código: `t2_04_ejercicio_strings_js.html`

``` javascript
function analizarCadena(texto) {
    return {
        longitud: texto.length,
        mayus: texto.toUpperCase(),
        minus: texto.toLowerCase(),
        primeraPalabra: texto.split(" ")[0]
    };
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_4)

#### Refactorización a funciones flecha (Arrow functions / Lambdas) {#ej_2_5}

Tomar las funciones de ejercicios anteriores y reescribirlas empleando la sintaxis moderna de funciones flecha con retorno implícito en una línea.

Ejemplo / Pauta de Código: `t2_05_ejercicio_lambdas_js.html`

``` javascript
const sumar = (a, b) => a + b;
const calcularPrecio = (base, iva = 0.21) => base * (1 + iva);
const cuadrado = x => x * x;
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_5)

#### Determinación de paridad (par / impar) {#ej_2_6}

Escribir una función que determine si un número entero suministrado por el usuario es par o impar y muestre la frase correspondiente.

Ejemplo / Pauta de Código: `t2_06_par_impar3_1.html`

``` javascript
function determinarParidad(n) {
    return n % 2 === 0 ? "El número es par" : "El número es impar";
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_6)

#### Detección de mayúsculas, minúsculas o mezcla {#ej_2_7}

Definir una función que reciba una cadena de texto y determine si está formada exclusivamente por mayúsculas, solo por minúsculas o por una mezcla de ambas.

Ejemplo / Pauta de Código: `t2_07_mayus_minus_js.html`

``` javascript
function tipoCasing(cadena) {
    if (cadena === cadena.toUpperCase()) return "Solo mayúsculas";
    if (cadena === cadena.toLowerCase()) return "Solo minúsculas";
    return "Mezcla de mayúsculas y minúsculas";
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_7)

#### Verificador de palíndromos {#ej_2_8}

Crear una función que determine si una frase es un palíndromo (se lee igual de izquierda a derecha ignorando espacios, signos y mayúsculas).

Ejemplo / Pauta de Código: `t2_08_palindromo_js.html`

``` javascript
function esPalindromo(cadena) {
    let limpia = cadena.toLowerCase().replace(/[^a-z0-9]/g, "");
    let invertida = limpia.split("").reverse().join("");
    return limpia === invertida;
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_8)

#### Tabla de multiplicar con rango configurable (desde / hasta) {#ej_2_9}

Construir una función avanzada que reciba el número a multiplicar y los límites de inicio y fin del rango (ej. del 5 al 15) generando la tabla respectiva.

Ejemplo / Pauta de Código: `t2_09_tabla_multiplicar_js.html`

``` javascript
function tablaRango(num, desde = 1, hasta = 10) {
    for (let i = desde; i <= hasta; i++) {
        console.log(`${num} x ${i} = ${num * i}`);
    }
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_9)

#### Extracción de ruta, nombre de archivo y extensión {#ej_2_10}

Dada una ruta de archivo completa (ej. '/var/www/html/index.php'), crear una función que extraiga el directorio padre, el nombre del archivo y su extensión.

Ejemplo / Pauta de Código: `t2_10_ejercicio_strings_js.html`

``` javascript
function descomponerRuta(path) {
    const partes = path.split("/");
    const archivo = partes.pop();
    const extension = archivo.split(".").pop();
    return { directorio: partes.join("/"), archivo, extension };
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_10)

#### Operaciones básicas y recorrido de un array {#ej_3_1}

Crear un array de nombres, acceder por índice, modificar elementos, añadir al final con push() y recorrerlo con un bucle for tradicional y for..of.

Ejemplo / Pauta de Código: `t3_01_arrays_js.html`

``` javascript
let alumnos = ["Ana", "Bernardo", "Clara"];
alumnos.push("David");
for (const a of alumnos) { console.log(a); }
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_1)

#### Ordenación numérica y alfabética de arrays con sort() {#ej_3_2}

Demostrar la diferencia entre sort() por defecto (alfabético) y sort() con función de comparación numérica para ordenar números de forma ascendente y descendente.

Ejemplo / Pauta de Código: `t3_02_arrays_ordenacion_js.html`

``` javascript
let nums = [40, 100, 1, 5, 25, 10];
nums.sort((a, b) => a - b); // Ascendente
console.log(nums); // [1, 5, 10, 25, 40, 100]
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_2)

#### Funciones que reciben y devuelven colecciones de arrays {#ej_3_3}

Definir una función que reciba un array numérico y devuelva un nuevo array con el cuadrado de cada número sin mutar el original.

Ejemplo / Pauta de Código: `t3_03_funciones_arrays_js.html`

``` javascript
function elevarCuadrados(arr) {
    return arr.map(x => x ** 2);
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_3)

#### Filtrado manual de arrays por condición {#ej_3_4}

Crear una función que filtre un array numérico devolviendo únicamente los elementos pares mayores a un valor umbral dado.

Ejemplo / Pauta de Código: `t3_04_funciones_arrays_js.html`

``` javascript
function filtrarParesMayores(arr, umbral) {
    return arr.filter(n => n % 2 === 0 && n > umbral);
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_4)

#### Array de objetos literales (Personas / Contactos) {#ej_3_5}

Definir una lista de personas con propiedades nombre, edad y ciudad. Iterar sobre la colección para calcular la edad media y buscar residentes de una ciudad.

Ejemplo / Pauta de Código: `t3_05_objetos_js.html`

``` javascript
const personas = [
    { nombre: "Laura", edad: 22, ciudad: "Valencia" },
    { nombre: "Marcos", edad: 35, ciudad: "Alicante" }
];
let media = personas.reduce((acc, p) => acc + p.edad, 0) / personas.length;
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_5)

#### Búsqueda y conteo de ocurrencias en arrays {#ej_3_6}

Dado un array de elementos repetidos, crear una función que cuente cuántas veces aparece un elemento específico.

Ejemplo / Pauta de Código: `t3_06_funciones_arrays_js.html`

``` javascript
function contarOcurrencias(arr, valor) {
    return arr.filter(item => item === valor).length;
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_6)

#### Transformación e iteración funcional con forEach {#ej_3_7}

Utilizar forEach() para aplicar formato y generar una lista de elementos en consola o en una lista HTML.

Ejemplo / Pauta de Código: `t3_07_arrays_foreach_js.html`

``` javascript
const items = ["Monitor", "Teclado", "Ratón"];
items.forEach((item, idx) => {
    console.log(`${idx + 1}. ${item}`);
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_7)

#### Uso de filter() para filtrado de catálogos {#ej_3_8}

Implementar un filtro sobre un catálogo de productos para obtener aquellos que tengan stock disponible y precio inferior a un valor dado.

Ejemplo / Pauta de Código: `t3_08_arrays_filter_js.html`

``` javascript
const prods = [{nom: "A", precio: 10, stock: true}, {nom: "B", precio: 50, stock: false}];
const accesibles = prods.filter(p => p.stock && p.precio < 20);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_8)

#### Localización con find() y findIndex() {#ej_3_9}

Buscar el primer objeto en una colección que satisfaga un identificador único con find() y determinar su índice numérico con findIndex().

Ejemplo / Pauta de Código: `t3_09_arrays_buscar_js.html`

``` javascript
const usuarios = [{id: 101, user: "admin"}, {id: 102, user: "guest"}];
const admin = usuarios.find(u => u.id === 101);
const idx = usuarios.findIndex(u => u.id === 101);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_9)

#### Algoritmo de cálculo de letra del DNI español {#ej_3_10}

A partir de un array con las 23 letras de control oficiales, calcular la letra del DNI dividiendo el número entre 23 y tomando el resto como índice del array.

Ejemplo / Pauta de Código: `t3_10_calculoDNI_js.html`

``` javascript
const LETRAS = ["T","R","W","A","G","M","Y","F","P","D","X","B","N","J","Z","S","Q","V","H","L","C","K","E"];
function calcularLetraDNI(numero) {
    if (numero < 0 || numero > 99999999) return null;
    return LETRAS[numero % 23];
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_10)

#### Exploración y conteo de nodos en el DOM {#ej_4_1}

A partir de una página HTML con enlaces y párrafos, usar {{< g "javascript" "JavaScript" >}} para contar el número total de enlaces, la dirección a la que apunta el penúltimo enlace y el número de enlaces que apuntan a un dominio específico.

Ejemplo / Pauta de Código: `t4_01_pruebaDOM_js.html`

``` javascript
const enlaces = document.getElementsByTagName("a");
console.log("Número total de enlaces: " + enlaces.length);
if (enlaces.length >= 2) {
    console.log("Penúltimo enlace: " + enlaces[enlaces.length - 2].href);
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_1)

#### Selección moderna con querySelector y querySelectorAll {#ej_4_2}

Reescribir el ejercicio anterior sustituyendo getElementsByTagName por los selectores querySelector y querySelectorAll y aplicando clases {{< g "css" "CSS" >}} dinámicas.

Ejemplo / Pauta de Código: `t4_02_pruebaDOM2_js.html`

``` javascript
const todosEnlaces = document.querySelectorAll("a");
const enlacesW3C = document.querySelectorAll("a[href*='w3schools.com']");
console.log(`Enlaces a W3C: ${enlacesW3C.length}`);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_2)

#### Creación e inserción de nuevos elementos dinámicos {#ej_4_3}

Crear un nuevo párrafo con document.createElement(), asignarle texto y estilo, e insertarlo dentro de un contenedor mediante appendChild().

Ejemplo / Pauta de Código: `t4_03_pruebaDOM2_js.html`

``` javascript
const nuevoP = document.createElement("p");
nuevoP.textContent = "Este párrafo ha sido añadido dinámicamente.";
nuevoP.classList.add("text-primary", "fw-bold");
document.querySelector("#contenedor").appendChild(nuevoP);
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_3)

#### Modificación de texto y clases en tiempo real {#ej_4_4}

Al pulsar un botón, modificar el texto de un elemento existente mediante textContent y alternar su apariencia con classList.toggle().

Ejemplo / Pauta de Código: `t4_04_pruebaDOM2_js.html`

``` javascript
const el = document.querySelector("#info");
el.textContent = "Contenido actualizado con éxito";
el.classList.toggle("alert-success");
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_4)

#### Mostrar y ocultar contenido interactivo (Toggle) {#ej_4_5}

Crear un mecanismo para mostrar y ocultar secciones de texto al pulsar un enlace 'Seguir leyendo' o 'Ocultar'.

Ejemplo / Pauta de Código: `t4_05_pruebaDOM_js.html`

``` javascript
const seccion = document.querySelector("#masTexto");
const btn = document.querySelector("#btnToggle");
if (seccion.style.display === "none") {
    seccion.style.display = "block";
    btn.textContent = "Ocultar";
} else {
    seccion.style.display = "none";
    btn.textContent = "Seguir leyendo";
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_5)

#### Gestión dinámica de filas y celdas en tablas HTML {#ej_4_6}

Añadir nuevas filas (\<tr\>) y celdas (\<td\>) a una tabla de datos mediante botones de {{< g "formulario" "formulario" >}} y permitir la eliminación de filas seleccionadas.

Ejemplo / Pauta de Código: `t4_06_pruebaDOM_js.html`

``` javascript
const tabla = document.querySelector("#miTabla tbody");
const fila = tabla.insertRow();
const c1 = fila.insertCell(0);
const c2 = fila.insertCell(1);
c1.textContent = "Nuevo Producto";
c2.textContent = "19.99 €";
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_4_6)

#### Interacción de ratón sobre imágenes (mouseenter / mouseleave) {#ej_5_1}

Colocar tres imágenes en la página y asociar manejadores de eventos para aumentar su tamaño o cambiar el borde al situar el ratón encima y restaurarlo al salir.

Ejemplo / Pauta de Código: `t5_01_eventos_imagenes_js.html`

``` javascript
const imgs = document.querySelectorAll(".zoom-img");
imgs.forEach(img => {
    img.addEventListener("mouseenter", () => img.classList.add("shadow-lg"));
    img.addEventListener("mouseleave", () => img.classList.remove("shadow-lg"));
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_1)

#### Eventos de formulario: focus, blur y change {#ej_5_2}

Resaltar los campos de entrada al recibir el foco (focus), eliminar el resaltado al perderlo (blur) y convertir el texto a mayúsculas al cambiar (change).

Ejemplo / Pauta de Código: `t5_02_eventos_form_js.html`

``` javascript
const input = document.querySelector("#txtNombre");
input.addEventListener("focus", () => input.classList.add("border-primary"));
input.addEventListener("blur", () => input.classList.remove("border-primary"));
input.addEventListener("change", () => input.value = input.value.toUpperCase());
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_2)

#### Demostración de flujo de propagación: Bubbling vs Capturing {#ej_5_3}

Crear tres cajas anidadas (abuelo, padre, hijo) con manejadores de clic para visualizar en consola el orden de disparo por burbujeo y probar stopPropagation().

Ejemplo / Pauta de Código: `t5_03_bubbling_capturing_js.html`

``` javascript
hijo.addEventListener("click", (e) => {
    console.log("Clic en hijo");
    e.stopPropagation(); // Detiene el burbujeo al padre
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_3)

#### Extracción de coordenadas y teclas del objeto Event {#ej_5_4}

Capturar los movimientos del ratón en la página para mostrar las coordenadas X e Y en tiempo real, e interceptar eventos de teclado para indicar qué tecla se ha pulsado.

Ejemplo / Pauta de Código: `t5_04_info_eventos_js.html`

``` javascript
document.addEventListener("mousemove", (e) => {
    infoCoord.textContent = `X: ${e.clientX}, Y: ${e.clientY}`;
});
document.addEventListener("keydown", (e) => {
    infoTecla.textContent = `Tecla pulsada: ${e.key} (Código: ${e.code})`;
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_4)

#### API de arrastrar y soltar (Drag and Drop) {#ej_5_5}

Implementar un sistema de arrastrar y soltar donde elementos con draggable='true' puedan moverse entre dos zonas contenedoras diferenciadas.

Ejemplo / Pauta de Código: `t5_05_drag_drop_js.html`

``` javascript
item.addEventListener("dragstart", (e) => e.dataTransfer.setData("id", e.target.id));
zona.addEventListener("dragover", (e) => e.preventDefault());
zona.addEventListener("drop", (e) => {
    e.preventDefault();
    zona.appendChild(document.getElementById(e.dataTransfer.getData("id")));
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_5)

#### Encapsulación de eventos con IIFE {#ej_5_6}

Reescribir el código de gestión de eventos dentro de una función autoejecutable (Immediately Invoked Function Expression) para proteger el ámbito global.

Ejemplo / Pauta de Código: `t5_06_info_eventos_iife_js.html`

``` javascript
(function() {
    // Código privado y seguro
    const btn = document.querySelector("#btn");
    btn.addEventListener("click", () => alert("Acción privada"));
})();
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_6)

#### Delegación de eventos en listas dinámicas {#ej_5_7}

Asociar un único escuchador de eventos en el elemento contenedor padre (\<ul\>) y detectar mediante event.target cuál de los elementos hijos (\<li\>) fue pulsado.

Ejemplo / Pauta de Código: `t5_07_eventos_js.html`

``` javascript
document.querySelector("#lista").addEventListener("click", (e) => {
    if (e.target.tagName === "LI") {
        e.target.classList.toggle("text-decoration-line-through");
    }
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_7)

#### Interceptar envío con preventDefault() {#ej_5_8}

Interceptar el evento submit de un formulario, prevenir el envío automático si las condiciones no se cumplen y mostrar un resumen en pantalla.

Ejemplo / Pauta de Código: `t5_08_info_eventos_js.html`

``` javascript
form.addEventListener("submit", (e) => {
    if (!validarCampos()) {
        e.preventDefault();
        alert("Corrija los errores antes de enviar.");
    }
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_5_8)

#### Validación básica de campos obligatorios y checkboxes {#ej_6_1}

Comprobar que los campos de texto no estén vacíos, que se haya seleccionado al menos una opción en un radio button y que el checkbox de condiciones esté marcado.

Ejemplo / Pauta de Código: `t6_01_form_js.html`

``` javascript
function validarFormulario(form) {
    if (form.nombre.value.trim() === "") return false;
    if (!form.acepto.checked) return false;
    return true;
}
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_1)

#### Validación de formatos con Expresiones Regulares {#ej_6_2}

Validar campos complejos mediante expresiones regulares: formato de email, número de teléfono español de 9 dígitos y código postal.

Ejemplo / Pauta de Código: `t6_02_form_js.html`

``` javascript
const regexEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const regexTel = /^[6789]\d{8}$/;
const regexCP = /^(?:0[1-9]|[1-4]\d|5[0-2])\d{3}$/;
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_2)

#### Validación completa con HTML5 Constraint Validation y Bootstrap {#ej_6_3}

Construir un formulario profesional con {{< g "bootstrap" "Bootstrap" >}} 5, aplicar atributos nativos {{< g "html5" "HTML5" >}} y la Constraint Validation API (setCustomValidity) con feedback visual (.is-invalid).

Ejemplo / Pauta de Código: `t6_03_form_js.html`

``` javascript
form.addEventListener("submit", (e) => {
    if (!form.checkValidity()) {
        e.preventDefault();
        e.stopPropagation();
    }
    form.classList.add("was-validated");
});
```

Solución interactiva disponible [Ver Solución Comentada](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_3)
