+++
title = "3. Gestión de Arrays y Datos Complejos"
weight = 3
aliases = ["/javascript/archivos/03_arrays.html"]
+++

Estructuras de datos dinámicas en {{< g "javascript" "JavaScript" >}}: colecciones indexadas (Arrays), paso por referencia en memoria, bucles iterativos (for, for..in, for..of), operaciones mutadoras (push, unshift, pop, shift, splice), ordenación con sort y comparador personalizado, métodos funcionales (map, filter, every, some, forEach) y objetos literales.

## Manipulación Básica de Arrays en JavaScript {#sec3-1}

Un **array** es una estructura de datos que permite almacenar múltiples valores bajo un único identificador de variable.

En muchos lenguajes (como C o Java clásico), los arrays poseen una longitud fija predeterminada. Sin embargo, en JavaScript **tienen tamaño dinámico** (actúan internamente como vectores o listas dinámicas redimensionables) y pueden contener elementos de **tipos heterogéneos** (números, cadenas, booleanos, objetos e incluso otros arrays combinados):

``` javascript
// Formas de inicializar un array:
let conjunto1 = [];                          // Sintaxis literal recomendada
let conjunto2 = new Array();                  // Constructor genérico
let conjunto3 = new Array(10);                // Con tamaño inicial de 10 posiciones

// Array heterogéneo con valores iniciales:
let mixto = [10, "Hola", 3.5, true];
```

Para acceder o modificar una posición se utiliza la indexación mediante corchetes `[posición]`, empezando siempre por el índice `0`:

``` javascript
mixto[0] = 20;          // Modifica el primer elemento
mixto.push("Buenas");   // Añade un nuevo elemento al final del array
```

> **Nota: Posiciones no correlativas y huecos vacíos**
>
> Si asignamos un valor a un índice muy superior (por ejemplo `a[10] = "Fin"` en un array vacío), JavaScript crea las posiciones intermedias asignándoles el valor `undefined`.

## Arrays y Paso por Referencia en Memoria {#sec3-1-1}

Existe una diferencia crucial entre variables primitivas y arrays en cuanto a su asignación en memoria:

###### Copia por Valor (Tipos Simples)

Al asignar un número o texto a otra variable, se copia su valor de forma independiente:

``` javascript
let a = 3;
let b = a;
b = 4;
console.log(a); // Sigue valiendo 3
```

###### Paso por Referencia (Arrays y Objetos)

Al asignar un array a otra variable, ambas apuntan a la **misma dirección de memoria**:

``` javascript
let datos = [1, 2, 3, 4];
let datos2 = datos; // Misma referencia
datos2[0] = 10;
console.log(datos);  // [10, 2, 3, 4] ¡Afectado!
```

> **Nota: Clonación real (Shallow Copy)**
>
> Para crear una copia independiente de un array y evitar mutaciones no deseadas, podemos usar el operador spread de ES6: `let copia = [...datos];` o el método `datos.slice()`.

## Estructuras de Recorrido de Arrays {#sec3-2}

Para iterar secuencialmente sobre los elementos de un array disponemos de tres sintaxis principales:

###### 1. Bucle for Clásico

Control total mediante el índice numérico y la propiedad `.length`:

``` javascript
for (let i = 0; i < lista.length; i++) {
    console.log(lista[i]);
}
```

###### 2. Bucle for..in

Itera sobre los **índices o claves** de la colección:

``` javascript
for (let indice in lista) {
    console.log(lista[indice]);
}
```

###### 3. Bucle for..of (ES6)

Itera directamente sobre los **valores** (sintaxis más limpia):

``` javascript
for (let valor of lista) {
    console.log(valor);
}
```

## Operaciones Esenciales y Métodos Mutadores {#sec3-3}

A continuación se resumen los métodos fundamentales de la API estándar de Array:

| Método                             | Efecto / Comportamiento                                                                       | Ejemplo                             |
|------------------------------------|-----------------------------------------------------------------------------------------------|-------------------------------------|
| `push(...elems)`                   | Añade elementos al **final** del array.                                                       | `datos.push(5, 6);`                 |
| `unshift(...elems)`                | Inserta elementos al **principio** desplazando el resto.                                      | `datos.unshift(0);`                 |
| `pop()`                            | Elimina y devuelve el **último** elemento.                                                    | `let ultimo = datos.pop();`         |
| `shift()`                          | Elimina y devuelve el **primer** elemento.                                                    | `let primero = datos.shift();`      |
| `join(delimitador)`                | Une todos los elementos en un string separados por el delimitador.                            | `datos.join(" : "); // "1 : 2 : 3"` |
| `concat(array2)`                   | Concatena arrays sin mutar los originales devolviendo uno nuevo.                              | `let unidos = a1.concat(a2);`       |
| `slice(inicio, fin)`               | Extrae un subarray sin modificar el original (fin no incluido).                               | `datos.slice(1, 3);`                |
| `splice(pos, cant, ...add)`        | **Método navaja suiza:** elimina `cant` elementos desde `pos` e inserta nuevos opcionalmente. | `datos.splice(1, 2, 20, 30);`       |
| `reverse()`                        | Invierte el orden de los elementos in-place.                                                  | `datos.reverse();`                  |
| `indexOf(elem)` / `includes(elem)` | Busca el elemento devolviendo su índice (o -1), o un booleano `true/false`.                   | `datos.includes(10);`               |

#### Ejercicio 3.1: Secuencia Completa de Operaciones con Arrays

En `01_arrays_js.html`, realizar los siguientes pasos imprimiendo cada estado separado por `"=>"` con `join()`:

1.  Crear un array inicial con 4 elementos numéricos.
2.  Concatenar 2 elementos al final (`push`) y 2 al principio (`unshift`).
3.  Eliminar las posiciones de la 3 a la 5 (ambas incluidas) con `splice()`.
4.  Insertar 2 elementos entre el penúltimo y el último mediante `splice()`.
5.  Invertir el array con `reverse()`.

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t3_01_arrays_js.html) [Ver Código Resuelto](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_1)

## Ordenación de Arrays (Método sort) {#sec3-4}

El método `array.sort()` ordena los elementos in-place. Por defecto realiza una **ordenación alfabética basada en cadenas UTF-16**:

``` javascript
let nombres = ["Juan", "Ana", "Laura", "Blas"];
nombres.sort(); // ["Ana", "Blas", "Juan", "Laura"]

// ¡Atención con números!:
let nums = [20, 4, 10];
nums.sort(); // [10, 20, 4] ¡Ordena como texto ("10" < "20" < "4")!
```

#### Función Comparadora Personalizada

Para ordenar números correctamente o definir criterios complejos, pasamos una función comparadora `(a, b)` que devuelve:

- **Valor negativo (\< 0):** si `a` debe situarse antes que `b`.
- **Valor positivo (\> 0):** si `a` debe situarse después que `b`.
- **Cero (0):** si ambos valores son equivalentes.

``` javascript
let datos = [20, 4, 6, 2, 10];

// Ordenación numérica ascendente (menor a mayor):
datos.sort((a, b) => a - b); // [2, 4, 6, 10, 20]

// Ordenación numérica descendente (mayor a menor):
datos.sort((a, b) => b - a); // [20, 10, 6, 4, 2]
```

#### Ejercicio 3.2: Ordenación Numérica de Mayor a Menor

En `02_arrays_ordenacion_js.html`, definir un array de números desordenados y mostrarlo ordenado de mayor a menor utilizando `sort((a,b) => b - a)`.

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t3_02_arrays_ordenacion_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_2)

## Operaciones Funcionales Avanzadas {#sec3-4-1}

JavaScript incorpora métodos funcionales que reciben funciones callback o lambdas para transformar, filtrar y validar colecciones:

| Método        | Propósito                                                 | Resultado Devuelto | Ejemplo con Arrow Function                 |
|---------------|-----------------------------------------------------------|--------------------|--------------------------------------------|
| `every(cb)`   | Comprueba si **todos** los elementos cumplen la condición | Booleano           | `datos.every(n => n % 2 === 0);`           |
| `some(cb)`    | Comprueba si **al menos uno** cumple la condición         | Booleano           | `datos.some(n => n > 10);`                 |
| `forEach(cb)` | Ejecuta una acción sobre cada elemento (recorrido)        | `undefined`        | `datos.forEach(n => console.log(n));`      |
| `filter(cb)`  | Filtra y devuelve los elementos que cumplen el predicado  | Nuevo Array        | `let mayores = datos.filter(n => n > 10);` |
| `map(cb)`     | Transforma cada elemento devolviendo una nueva colección  | Nuevo Array        | `let dobles = datos.map(n => n * 2);`      |

#### Ejercicio 3.3: Comprobar Múltiplos con every()

En `03_funciones_arrays_js.html`, función que recibe un array y un número (valor por defecto 2) y determina si todos los elementos son múltiplos de dicho divisor usando `every()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_03_funciones_arrays_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_3)

#### Ejercicio 3.4: Encadenamiento filter() y map()

En `04_funciones_arrays_js.html`, a partir de un array numérico con positivos y negativos, filtrar únicamente los positivos y transformarlos para almacenar sus cuadrados con lambdas.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_04_funciones_arrays_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_4)

## Objetos Literales en JavaScript {#sec3-5}

Un **objeto literal** agrupa propiedades en formato clave-valor delimitado por llaves `{ ... }`:

``` javascript
let persona = {
    nombre: "Nacho",
    edad: 43,
    telefono: "611223344"
};

// Acceso mediante la notación punto:
console.log(persona.nombre); // "Nacho"

// Adición dinámica de propiedades:
persona.direccion = "C/ Mayor 13";
```

#### Arrays de Objetos (Estructura Tabular / JSON)

La combinación de arrays y objetos es la base con la que viaja la información estructurada en la web moderna (APIs REST):

``` javascript
let personas = [
    { nombre: "Nacho",   edad: 43, telefono: "611223344" },
    { nombre: "Javier",  edad: 55, telefono: "123456789" },
    { nombre: "Antonio", edad: 50, telefono: "123456788" }
];

// Ordenación por nombre utilizando localeCompare():
personas.sort((a, b) => a.nombre.localeCompare(b.nombre));
```

## Boletín Oficial de Ejercicios del Tema 3 (10 Ejercicios) {#sec-ejercicios}

[Catálogo Global](../../ud05-javascript/practicas/07-ejercicios-practicos-de-javascript/)

Ejercicios del 3.5 al 3.10 planteados en el manual oficial del Tema 3:

Ejercicio 3.5

Array con datos de personas, ordenación ascendente por nombre mediante `localeCompare()` y visualización en el documento.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_05_objetos_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_5) Ejercicio 3.6

Array de números enteros y función con `array.every()` que devuelve si todos los elementos son pares.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_06_funciones_arrays_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_6) Ejercicio 3.7

Array de nombres de alumnos ordenado alfabéticamente y mostrado numerado en pantalla mediante recorrido con `forEach()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_07_arrays_foreach_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_7) Ejercicio 3.8

Función que recibe un array numérico y devuelve un nuevo array filtrado que contiene exclusivamente los números pares usando `filter()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_08_arrays_filter_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_8) Ejercicio 3.9

Función `arrayContieneValor(array, valor)` que devuelve la posición del elemento si existe en la colección, o -1 en caso contrario.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_09_arrays_buscar_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_9) Ejercicio 3.10

Algoritmo oficial del DNI: validar rango numérico, calcular el resto módulo 23 para indexar en el array de letras y contrastar con la letra introducida.

[Probar](../../javascript/material/ejercicios/aprendizaje/t3_10_calculoDNI_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_3_10)

###### En esta página

[Ver PDF Original](../../javascript/material/t3_arrays.pdf)
