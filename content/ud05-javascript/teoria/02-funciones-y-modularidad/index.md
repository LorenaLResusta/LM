+++
title = "2. Funciones y Modularidad"
weight = 2
aliases = ["/javascript/archivos/02_funciones.html"]
+++

Estructuración modular de aplicaciones en {{< g "javascript" "JavaScript" >}}: creación de funciones, paso de argumentos, valores predeterminados en ES6, retornos de datos, ámbito de variables (local vs global), modo estricto, métodos predefinidos (String, Math, Date), funciones anónimas, expresiones lambda (arrow functions) y carga de múltiples archivos externos.

## Definición de Funciones {#sec2-1}

Si colocamos cualquier instrucción JavaScript suelta en una página, se ejecutará nada más cargar el documento, y habitualmente no es lo deseado. Lo natural es que el código se active o responda a medida que el usuario realiza acciones (por ejemplo, pulsar un botón, validar un {{< g "formulario" "formulario" >}} o seleccionar un menú).

Para evitar la ejecución inmediata, estructurar la lógica en bloques reutilizables y mantener un código limpio, utilizamos **funciones**. Una función es un fragmento de código con nombre que podemos invocar en cualquier momento tantas veces como sea necesario.

Se crean con la palabra reservada `function`, seguida del identificador y un par de paréntesis `()`. Entre llaves `{ ... }` se colocan las sentencias que forman su cuerpo:

``` javascript
function sumaVariables() {
    let num1 = 2;
    let num2 = 6;
    let suma = num1 + num2;
    alert("El resultado de la suma es " + suma);
}
```

Para activar este bloque cuando el usuario interactúa (por ejemplo al hacer clic sobre un párrafo de texto), se vincula la llamada entre paréntesis:

``` html
<p onclick="sumaVariables()">Haz clic aquí para sumar variables</p>
```

> **Nota: Hoisting de funciones**
>
> En JavaScript tradicional con declaraciones `function`, el orden en el que se definen las funciones es indiferente: el motor las eleva (hoisting) en la fase de análisis, por lo que pueden invocarse antes o después de la línea donde están declaradas.

## Uso de Parámetros {#sec2-1-1}

Entre los paréntesis de una función podemos definir, separados por comas, variables denominadas **parámetros**. Estos reciben valores (argumentos) desde el punto donde se invoca la función para trabajar dinámicamente con ellos:

``` javascript
function sumaDatos(num1, num2) {
    let suma = num1 + num2;
    alert("El resultado de la suma es " + suma);
}
```

Al llamarla, le pasamos los datos concretos que se asignarán en orden a `num1` y `num2`:

``` javascript
// Invocación con argumentos 3 y 5:
sumaDatos(3, 5); // Muestra 8
```

> **Nota: Nomenclatura Camel Case**
>
> En JavaScript es convención estándar que tanto los nombres de funciones como de variables comiencen en minúscula y cada palabra sucesiva inicie en mayúscula (ejemplo: `sumaDatos`, `calcularPrecioTotal`, `nombreUsuario`).

#### Ejercicio 2.1: Cuatro Operaciones Básicas con Parámetros

Crear un documento llamado `01_operaciones_funcion_js.html` con cuatro párrafos en HTML: *"Suma"*, *"Resta"*, *"Multiplicación"* y *"División"*.

- Definir cuatro funciones (`sumar`, `restar`, `multiplicar`, `dividir`) que reciban dos números como parámetro.
- Vincular cada párrafo mediante `onclick` para que al pulsar se llame a la función correspondiente pasándole los números deseados.

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t2_01_operaciones_funcion_js.html) [Ver Código Resuelto](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_1)

## Número de Parámetros y Parámetros por Defecto {#sec2-1-2}

JavaScript es muy flexible en el paso de argumentos:

- Si llamamos a una función con **menos argumentos** de los declarados, los parámetros ausentes toman el valor `undefined`.
- Si enviamos **argumentos de más**, el intérprete no da error y simplemente descarta los sobrantes (accesibles internamente mediante el objeto `arguments` o el operador rest `...args`).

A partir del estándar ECMAScript 2015 (ES6), podemos establecer **valores predeterminados** directamente en la cabecera de la función:

``` javascript
function sumaDatos(num1, num2 = 0) {
    let suma = num1 + num2;
    alert("El resultado de la suma es " + suma);
}

sumaDatos(3, 2); // Resultado: 5 (num2 toma 2)
sumaDatos(3);    // Resultado: 3 (num2 adopta automáticamente el valor por defecto 0)
```

> **Atención: Regla de diseño**
>
> Los parámetros con valores por defecto deben colocarse siempre **al final de la lista** de parámetros, para no alterar la correspondencia de los argumentos obligatorios.

## Tipo de Retorno (Sentencia return) {#sec2-1-3}

En la mayoría de los casos no deseamos que la función muestre directamente una alerta, sino que **calcule y devuelva un resultado** para almacenarlo en una variable o encadenarlo en otras operaciones matemáticas:

``` javascript
function calcularPrecioTotal(precio, iva = 21) {
    let total = precio + (precio * iva / 100);
    return total; // Devuelve el valor calculado
}

let factura = calcularPrecioTotal(100);
console.log("Importe total con IVA: " + factura); // 121
```

La sentencia `return` interrumpe de inmediato la ejecución de la función y devuelve el valor especificado al punto de llamada. Si una función no incluye `return`, devuelve implícitamente `undefined`.

#### Ejercicio 2.2: Cálculo de Precios con IVA

Página `02_calcular_precio_js.html` con función `calcularPrecio(producto, precio, iva)` con valores por defecto *"Producto genérico"*, `100` y `21`. Validar que precio e IVA sean números e imprimir por consola.

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_02_calcular_precio_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_2)

#### Ejercicio 2.3: Tabla de Multiplicar Dinámica

Página `03_tabla_multiplicar_js.html` que solicita un número del 1 al 10 en bucle hasta ser válido y, mediante una función, escribe la tabla en el HTML como lista no ordenada (`<ul>`).

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_03_tabla_multiplicar_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_3)

## Variables Locales, Globales y Modo Estricto {#sec2-1-4}

El **ámbito (scope)** define en qué regiones del código es accesible una variable:

###### Variables Locales (Block Scope)

Una variable declarada con `let` o `const` dentro de una función o bloque `{ ... }` solo existe dentro de dicho bloque. Fuera de él, no es accesible. Si coincide de nombre con una variable global, la local prevalece (sombreado).

###### Variables Globales

Una variable declarada en el cuerpo principal del script (fuera de cualquier función) es global y accesible por todas las funciones de la página.

> **Nota: Modo Estricto ('use strict')**
>
> Si en JavaScript estándar asignamos un valor a una variable que nunca fue declarada con `let`, `const` o `var`, el motor crea automáticamente una variable global, lo que provoca fugas de memoria y errores sutiles. Para evitarlo, activamos el modo estricto al inicio del archivo:
>
> ``` javascript
> 'use strict';
>
> numero = 10; // ¡ReferenceError! En modo estricto obliga a usar let o const
> ```

## Funciones Predefinidas Útiles (Strings, Math, Date) {#sec2-2}

JavaScript proporciona métodos y utilidades integrados para simplificar las tareas cotidianas sobre textos, números y fechas:

### 2.2.1 Manejo de Cadenas de Texto (String)

| Propiedad / Método                | Descripción                                     | Ejemplo                           | Resultado         |
|-----------------------------------|-------------------------------------------------|-----------------------------------|-------------------|
| `texto.length`                    | Número de caracteres                            | `"Hola".length`                   | `4`               |
| `texto[i]` / `charAt(i)`          | Carácter en la posición indicada (inicia en 0)  | `"Hola".charAt(1)`                | `"o"`             |
| `indexOf(sub)`                    | Posición de la subcadena (-1 si no está)        | `"Hola buenas".indexOf("buenas")` | `5`               |
| `includes(sub)`                   | Comprueba si el texto contiene la subcadena     | `"Hola".includes("ol")`           | `true`            |
| `startsWith()` / `endsWith()`     | Verifica el inicio o final de la cadena         | `"foto.jpg".endsWith(".jpg")`     | `true`            |
| `toUpperCase()` / `toLowerCase()` | Convierte a mayúsculas o minúsculas             | `"Hola".toUpperCase()`            | `"HOLA"`          |
| `replace(viejo, nuevo)`           | Reemplaza la primera coincidencia               | `"Hola bu".replace("bu", "BU")`   | `"Hola BU"`       |
| `substring(inicio, fin)`          | Extrae entre dos índices (fin no incluido)      | `"Hola buenas".substring(5, 7)`   | `"bu"`            |
| `slice(inicio, fin)`              | Permite índices negativos desde el final        | `"archivo.pdf".slice(-3)`         | `"pdf"`           |
| `split(separador)`                | Parte la cadena y devuelve un Array             | `"1,2,3".split(",")`              | `["1", "2", "3"]` |
| `trim()`                          | Elimina espacios en blanco al inicio y al final | `" test ".trim()`                 | `"test"`          |

#### Ejercicio 2.4: Manipulación Avanzada de Cadenas

Página `04_ejercicio_strings_js.html` con tres funciones:

1.  Eliminar de un texto \$t_1\$ todas las apariciones de \$t_2\$.
2.  Comprobar si el nombre de un archivo corresponde a una imagen JPG o PNG (usando `endsWith()` o `slice()`).
3.  Validar si una matrícula es válida (compuesta por 4 dígitos y 3 letras mayúsculas).

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_04_ejercicio_strings_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_4)

### 2.2.2 Funciones Matemáticas (Objeto Math)

| Constante / Método                | Operación                       | Ejemplo                              | Resultado           |
|-----------------------------------|---------------------------------|--------------------------------------|---------------------|
| `Math.PI` / `Math.E`              | Constantes \$\pi\$ y \$e\$      | `Math.PI`                            | `3.14159265...`     |
| `Math.round(x)`                   | Redondeo al entero más próximo  | `Math.round(4.6)`                    | `5`                 |
| `Math.floor(x)` / `Math.ceil(x)`  | Aproxima por abajo / por arriba | `Math.ceil(3.12)`                    | `4`                 |
| `Math.min(...)` / `Math.max(...)` | Valor mínimo / máximo           | `Math.min(2, 6, 1, 7)`               | `1`                 |
| `Math.pow(base, exp)`             | Potencia (\$b^e\$)              | `Math.pow(3, 2)`                     | `9`                 |
| `Math.abs(x)`                     | Valor absoluto (\$\|x\|\$)      | `Math.abs(-3)`                       | `3`                 |
| `Math.sqrt(x)`                    | Raíz cuadrada (\$\sqrt{x}\$)    | `Math.sqrt(16)`                      | `4`                 |
| `Math.random()`                   | Número aleatorio en \$\[0, 1)\$ | `Math.floor(Math.random() * 10) + 1` | Entero entre 1 y 10 |

### 2.2.3 Gestión de Fechas (Objeto Date)

``` javascript
let fechaActual = new Date();                      // Fecha y hora exactas del sistema
let fechaEspecifica = new Date(2026, 3, 4);          // 4 de abril (mes 3, enero es 0)
let fechaIso = new Date("2026-04-04");              // A partir de cadena ISO
let milisegundos = Date.now();                       // Milisegundos transcurridos desde 01/01/1970
let formateada = fechaEspecifica.toLocaleDateString(); // Formato local: "4/4/2026"
```

## Opciones Avanzadas: Funciones Anónimas y Arrow Functions {#sec2-3}

### 2.3.1 Funciones Anónimas

Son funciones que carecen de nombre identificador. Habitualmente se asignan a una variable o se pasan como argumento inmediato a callbacks:

``` javascript
let suma = function(n1, n2) {
    return n1 + n2;
};

console.log(suma(4, 3)); // 7
```

### 2.3.2 Funciones Lambda o Arrow Functions (=\>)

Proporcionan una sintaxis compacta y limpia utilizando la flecha `=>`:

``` javascript
// Sintaxis con bloque:
let suma = (n1, n2) => {
    return n1 + n2;
};

// Retorno implícito directo (omitiendo llaves y palabra return):
let sumaCompacta = (n1, n2) => n1 + n2;

// Si tiene un único parámetro, se pueden omitir los paréntesis:
let cuadrado = x => x * x;
```

#### Ejercicio 2.5: Reescribir con Funciones Flecha

Crear la página `05_ejercicio_lambdas_js.html` repitiendo las funciones de cadenas del Ejercicio 2.4 pero implementadas obligatoriamente como funciones lambda (arrow functions).

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_05_ejercicio_lambdas_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_5)

### 2.3.3 Carga de Múltiples Archivos Fuente

En proyectos grandes es una buena práctica modularizar el código dividiéndolo en varios archivos independientes:

``` html
<script src="utilidades.js"></script>
<script src="validaciones.js"></script>
<script src="aplicacion.js"></script>
```

> **Atención: Conflicto de nombres**
>
> Si dos archivos definen una función con el mismo nombre, **prevalece siempre la del último script cargado** en el documento HTML.

## Boletín Oficial de Ejercicios del Tema 2 (10 Ejercicios) {#sec-ejercicios}

[Catálogo Global](../../ud05-javascript/practicas/07-ejercicios-practicos-de-javascript/)

Ejercicios del 2.6 al 2.10 planteados en el manual oficial del Tema 2:

Ejercicio 2.6

Función `esParImpar(n)` que determina si un número entero es par o impar devolviendo *"N es par"* o *"N es impar"*.

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_06_par_impar3_1.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_6) Ejercicio 2.7

Función que analiza una cadena e informa si está formada exclusivamente por mayúsculas, solo por minúsculas o por una mezcla de ambas.

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_07_mayus_minus_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_7) Ejercicio 2.8

Algoritmo de palíndromos: determina si una palabra o frase se lee exactamente igual de izquierda a derecha prescindiendo de espacios (ej. *"ana"*).

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_08_palindromo_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_8) Ejercicio 2.9

Pide dos números y un modo de visualización (LISTA o TABLA), generando la tabla de multiplicar desde el primer valor hasta el segundo.

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_09_tabla_multiplicar_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_9) Ejercicio 2.10

1\) Función `pathObtenerCarpetas(path)` para desglosar rutas Unix (`"./usr/bin/temp"`) en Array mediante `split('/')`.  
2) Función `reemplazar(texto, patron)` case-insensitive para eliminar todas las apariciones de una palabra dada.

[Probar](../../javascript/material/ejercicios/aprendizaje/t2_10_ejercicio_strings_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_2_10)

###### En esta página

[Ver PDF Original](../../javascript/material/t2_funciones.pdf)
