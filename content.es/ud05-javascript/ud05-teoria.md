---
title: "UD5 · Teoría"
weight: 1
bookToc: true
aliases: ["/javascript/archivos/01_introduccion.html", "/javascript/archivos/02_funciones.html", "/javascript/archivos/03_arrays.html", "/javascript/archivos/04_dom.html", "/javascript/archivos/05_eventos.html", "/javascript/archivos/06_formularios.html", "/javascript/index.html"]
---

# UD5 · JavaScript

Apartados de teoría de la unidad, en orden. Las prácticas de cada apartado están enlazadas al final.

## 1. Introducción y Programación Básica {#t-01}

Fundamentos de {{< g "javascript" "JavaScript" >}} en la web, métodos de inclusión en {{< g "html5" "HTML5" >}}, sintaxis esencial, interacción mediante alertas y consola, tipos de datos primitivos, operadores de comparación y coerción, y estructuras de control de flujo.

### ¿Qué es JavaScript? {#sec1-1}

**JavaScript** es un lenguaje de programación que se utiliza principalmente para crear **páginas web dinámicas**.

Una página web dinámica es aquella que incorpora efectos interactivos como textos que aparecen y desaparecen, animaciones visuales, acciones que se activan al pulsar botones, galerías multimedia y ventanas emergentes con mensajes de aviso al usuario.

> [!NOTE]
> **Lenguaje Interpretado**
>
> Técnicamente, JavaScript es un lenguaje de programación **interpretado** en tiempo de ejecución por el motor del navegador (como V8 en Chrome/Edge o SpiderMonkey en Firefox). Por tanto, no es necesario compilar los programas antes de probarlos: se ejecutan de forma inmediata al abrir o refrescar el documento HTML.

> [!NOTE]
> **Aclaración: JavaScript no es Java**
>
> A pesar de su nombre, JavaScript **no guarda ninguna relación directa con el lenguaje de programación Java**. Legalmente, JavaScript es una marca registrada originaria de la empresa Sun Microsystems (actualmente Oracle).

### Cómo incluir JavaScript en documentos HTML {#sec1-2}

Existen tres mecanismos estándar para incorporar código JavaScript dentro de un sitio web. A continuación analizamos cada uno en detalle:

#### 1.2.1 En el mismo documento

El código JavaScript se encierra entre etiquetas `<script>` y `</script>` y se puede situar en cualquier parte del documento. Aunque es técnicamente correcto incluir bloques de código en cualquier zona de la página, habitualmente se ha definido dentro de la cabecera del documento (dentro de la etiqueta `<head>`):

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Ejemplo de código JavaScript en el propio documento</title>
    <script>
        console.log("Hola mundo");
    </script>
</head>
<body>
    <p>Un párrafo de texto.</p>
</body>
</html>
```

#### 1.2.2 En un archivo externo (Recomendado)

Los archivos de código JavaScript son documentos normales de texto plano guardados con la extensión `.js`, que se pueden crear y editar con cualquier editor (Visual Studio Code, Notepad++, Nano, etc.).

Archivo: codigo.js

``` javascript
alert("Un mensaje de prueba");
```

Documento HTML (index.html)

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Enlace a script externo</title>
    <script src="/js/codigo.js"></script>
</head>
<body>
    <p>Un párrafo de texto.</p>
</body>
</html>
```

> [!TIP]
> **Ventajas clave**
>
> - Simplifica y limpia la estructura del documento HTML.
> - Permite reutilizar y cachear el mismo archivo JavaScript en todas las páginas de la aplicación.
> - Favorece la separación de responsabilidades (estructura en HTML, estilo en {{< g "css" "CSS" >}} y comportamiento en JS).

#### 1.2.3 Dentro de elementos del HTML (Inline)

Consiste en incrustar fragmentos de JavaScript directamente en atributos de {{< g "evento" "evento" >}} de etiquetas HTML:

``` html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Código inline</title>
</head>
<body>
    <p onclick="alert('Un mensaje de prueba')">Un párrafo de texto.</p>
</body>
</html>
```

**Inconveniente principal:** Ensucia innecesariamente el marcado HTML y complica enormemente el mantenimiento del código. En el desarrollo moderno solo se utiliza en casos muy aislados; la forma profesional es vincular escuchadores con `addEventListener` desde archivos externos.

### Ubicación de las etiquetas \<script\> {#sec1-3}

Al incluir archivos JavaScript externos o bloques propios, conviene tener muy presente en qué posición colocarlos dentro del árbol del documento HTML:

##### En la cabecera (\<head\>)

Adecuado si el script **únicamente contiene definiciones de funciones** que se activarán o lanzarán más adelante conforme el usuario interactúe con los botones o {{< g "formulario" "formularios" >}} de la página.

##### Al final del cuerpo (antes de \</body\>)

**Altamente recomendado** si el script contiene instrucciones que necesitan ejecutarse inmediatamente al cargar o si manipula elementos del {{< g "dom" "DOM" >}}. Así se garantiza que todo el HTML ya ha sido renderizado antes de que el script intente buscarlo.

> [!NOTE]
> **Atributos modernos de carga asíncrona**
>
> En HTML5 también disponemos de los atributos `defer` (descarga en segundo plano y ejecuta en orden una vez procesado el DOM) y `async` (descarga y ejecuta inmediatamente sin orden garantizado), colocados dentro de `<script src="..." defer>`.

### La etiqueta \<noscript\> {#sec1-4}

Algunos navegadores no disponen de soporte completo para JavaScript, otros permiten bloquearlo mediante extensiones y algunos usuarios deshabilitan activamente su ejecución por motivos de privacidad o accesibilidad.

El estándar HTML define la etiqueta `<noscript>` para mostrar un mensaje informativo o un diseño alternativo cuando el navegador del usuario **no puede ejecutar JavaScript**:

``` html
<body>
    <noscript>
        <div class="aviso-noscript">
            <p><strong>Bienvenido a Mi Sitio</strong></p>
            <p>
                La página que estás viendo requiere para su correcto funcionamiento el uso de JavaScript.
                Si lo has deshabilitado intencionadamente, por favor vuelve a activarlo en la configuración de tu navegador.
            </p>
        </div>
    </noscript>
    
    <!-- Resto del contenido habitual de la página -->
</body>
```

La etiqueta `<noscript>` se debe incluir en el interior de `<body>` (habitualmente al principio). El contenido dentro de ella puede contener cualquier elemento HTML (párrafos, encabezados, enlaces, imágenes).

### Detectar errores en JavaScript {#sec1-5}

A diferencia de los programas de escritorio (como los creados en C o Java), en lenguajes web que corren en el cliente como JavaScript no existe una ventana de terminal nativa abierta de forma predeterminada para ver las trazas de ejecución.

Todos los navegadores web modernos (Google Chrome, Mozilla Firefox, Microsoft Edge, Safari) incluyen **Herramientas para Desarrolladores (DevTools)** que se abren pulsando la tecla <span class="kbd">F12</span> o haciendo clic derecho sobre la página y seleccionando *Inspeccionar*.

#### 1.5.1 Consola y mensajes de depuración

La pestaña **Console (Consola)** de las DevTools es la herramienta más útil para programar en JavaScript, pues informa en tiempo real de los fallos sintácticos, excepciones y referencias no definidas.

Además de la instrucción clásica `alert()` (que bloquea la pantalla con una ventana emergente modal), podemos utilizar métodos del objeto `console` para enviar información sin interrumpir la navegación del usuario:

``` javascript
// 1. Mensaje de log informativo general
console.log("El script se ha inicializado correctamente.");

// 2. Mensaje de error destacado en rojo en la consola
console.error("El email está vacío");

// 3. Advertencia amarilla
console.warn("Atención: este campo es obligatorio para envíos internacionales.");
```

### Sintaxis Fundamental de JavaScript {#sec1-6}

La sintaxis es el conjunto de normas y reglas que determinan cómo deben escribirse las instrucciones para que el intérprete las considere válidas. Es muy parecida a la de lenguajes como C, C++ y Java:

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th>Regla de Sintaxis</th>
<th>Descripción y Pauta de Buenas Prácticas</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Espacios en blanco y saltos</td>
<td>El intérprete ignora los espacios y saltos de línea sobrantes. Se pueden tabular las líneas y espaciar los bloques para facilitar la legibilidad del código.</td>
</tr>
<tr class="even">
<td>Distinción de mayúsculas (Case-sensitive)</td>
<td>JavaScript distingue estrictamente mayúsculas de minúsculas. Las variables <code>miNumero</code>, <code>minumero</code> y <code>MINUMERO</code> son tres identificadores totalmente diferentes.</td>
</tr>
<tr class="odd">
<td>Tipado dinámico</td>
<td>No se indica el tipo de dato al declarar una variable (no hay <code>int</code>, <code>float</code> o <code>string</code> como en Java). Una misma variable puede almacenar un número y luego un texto a lo largo de su ciclo de vida.</td>
</tr>
<tr class="even">
<td>Punto y coma ( ; )</td>
<td>Aunque JavaScript cuenta con inserción automática de punto y coma (ASI), <strong>es una buena práctica obligatoria terminar cada sentencia con <code>;</code></strong> para evitar errores imprevistos al comprimir o minificar scripts.</td>
</tr>
<tr class="odd">
<td>Comentarios de código</td>
<td>Se admiten dos modalidades de comentarios para documentar la lógica:
<ul>
<li><strong>Una sola línea:</strong> precedidos por dos barras <code>// Comentario</code>.</li>
<li><strong>Multilínea:</strong> encerrados entre <code>/* ... */</code>.</li>
</ul></td>
</tr>
</tbody>
</table>

``` javascript
// Ejemplo de comentario de una sola línea
alert("Mensaje de prueba");

/* Los comentarios de varias líneas son muy útiles 
   cuando se necesita detallar la lógica o explicar
   el funcionamiento de algoritmos complejos */
alert("Segundo mensaje");
```

### El Primer Script Completo {#sec1-7}

A continuación se presenta un script básico pero 100% funcional integrado en una estructura HTML5 válida:

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>El primer script</title>
    <script>
        alert("¡Hola Mundo!");
    </script>
</head>
<body>
    <p>Esta página contiene el primer script ejecutado en el navegador.</p>
</body>
</html>
```

La instrucción `alert()` es una utilidad básica de JavaScript que detiene temporalmente la ejecución y muestra una pequeña ventana modal con el mensaje indicado entre comillas.

#### 1.7.1 Ejercicio 1.1: Separación de Script y Notificaciones

Modificar el primer script para cumplir con los siguientes requerimientos:

1.  Mover todo el código JavaScript a un archivo externo denominado `codigo.js`.
2.  Después del primer mensaje de bienvenida, mostrar otro cuadro con el texto: `"Soy el primer script"`.
3.  Incluir comentarios explicativos de una y varias líneas.
4.  Añadir en el HTML un bloque `<noscript>` para advertir a los usuarios que no tengan activado JavaScript.

[Probar Solución en Vivo](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_01.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

### Programación Básica en JavaScript {#sec1-8}

En esta sección se estudian los bloques de construcción esenciales: entrada y salida de datos, variables, tipos primitivos, coerción y operadores.

#### 1.8.1 Métodos de Comunicación con el Usuario

JavaScript ofrece varios mecanismos directos para intercambiar información con el usuario y con el entorno de desarrollo:

| Instrucción                               | Destino / Comportamiento                                                                                                                                                | Ejemplo de Código                         |
|-------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| `alert(mensaje)`                          | Muestra una ventana emergente modal que detiene la ejecución hasta pulsar Aceptar.                                                                                      | `alert("Hola, buenos días");`             |
| `console.log(msg)` / `console.error(msg)` | Escribe en la consola interna de depuración del navegador sin molestar al usuario.                                                                                      | `console.log("Datos cargados");`          |
| `document.write(html)`                    | Escribe contenido de texto o etiquetas directamente en el flujo del documento HTML.                                                                                     | `document.write("<p>Texto HTML</p>");`    |
| `prompt(mensaje)`                         | Abre un cuadro emergente con un campo de texto para que el usuario escriba un dato. **Devuelve una cadena de texto (String)** o `null` si el usuario pulsa en Cancelar. | `let nombre = prompt("Dime tu nombre:");` |

``` javascript
let nombre = prompt("Dime tu nombre");
if (nombre !== null) {
    alert("Hola " + nombre + ", ¡bienvenido al curso!");
}
```

#### 1.8.2 Variables y Buenas Prácticas

Las variables se emplean para almacenar valores en memoria que pueden variar a lo largo de la ejecución. Existen tres formas de crearlas en JavaScript:

| Sintaxis      | Estado | Comportamiento y Ámbito                                                                                       |
|---------------|--------|---------------------------------------------------------------------------------------------------------------|
| `let n1 = 5;` |        | Crea una variable local restringida al bloque de código actual `{ ... }`. Evita colisiones de nombres.        |
| `var n2 = 5;` |        | Forma clásica anterior a ES6. Posee ámbito de función (function scope) o global, y sufre de hoisting confuso. |
| `n3 = 5;`     |        | Asignación directa sin declarar. Crea una variable global implícita propensa a errores graves.                |

#### Declaración vs Inicialización

La palabra reservada `let` solo debe indicarse al definir por primera vez la variable (declaración). Si al declarar se le asigna un valor inicial, decimos que ha sido inicializada:

``` javascript
// Declaración separada de la asignación:
let numero_1;
let numero_2;

numero_1 = 3;
numero_2 = 1;

// Declaración e inicialización directa:
let resultado = numero_1 + numero_2; // Vale 4
```

#### Reglas de Identificadores

El nombre asignado a una variable debe obedecer obligatoriamente a estas dos normas:

- Solo puede estar formado por letras, números y los caracteres especiales `$` (dólar) y `_` (guion bajo).
- **El primer carácter jamás puede ser un número.**

Nombres Válidos: `let $numero1;` `let _$letra;` `let $$$otroNumero;` `let $_a_$4;` Nombres Incorrectos: `let 1numero; // Empieza por un número` `let numero; 1_123; // Contiene un punto y coma`

#### 1.8.3 Tipos de Variables Primitivas

#### 1.8.3.1 Numéricas

Almacenan valores enteros o decimales. Los decimales utilizan siempre el carácter `.` (punto) en vez de coma como separador:

``` javascript
let iva = 16;          // Entero
let total = 234.65;    // Decimal (punto flotante)
```

#### 1.8.3.2 Cadenas de Texto o Strings

Almacenan palabras, caracteres o textos completos encerrados entre comillas dobles (`"`) o simples (`'`):

``` javascript
let mensaje = "Bienvenido a nuestro sitio web";
let nombreProducto = 'Producto ABC';
let letraSeleccionada = 'c';
```

##### Comillas anidadas y Mecanismo de Escape

Cuando el propio texto contiene comillas o saltos de línea, podemos alternar comillas simples/dobles o utilizar la barra inclinada invertida (`\`) como carácter de escape:

| Si se desea incluir... | Secuencia de escape | Descripción                                                |
|------------------------|---------------------|------------------------------------------------------------|
| Una nueva línea        | ` `                 | Salto de línea en cuadros alert o cadenas                  |
| Un tabulador           | ` `                 | Espaciado horizontal tabular                               |
| Una comilla simple     | `'`                 | Permite incluir `'` dentro de un string delimitado por `'` |
| Una comilla doble      | `"`                 | Permite incluir `"` dentro de un string delimitado por `"` |
| Una barra invertida    | `\`                 | Permite imprimir el carácter `\` literal                   |

``` javascript
// Ejemplos de uso del escape:
let texto1 = 'Una frase con 'comillas simples' dentro';
let texto2 = "Una frase con "comillas dobles" dentro";
let multiLinea = "Primera línea
Segunda línea con tabulación:   OK";
```

#### Ejercicio 1.2: Cadenas de Texto con Comillas

Crear un documento llamado `02_comillas_js.html` modificando el primer script:

1.  El mensaje mostrado se debe almacenar previamente en una variable denominada `mensaje`.
2.  El contenido del mensaje debe incluir comillas simples, comillas dobles y saltos de línea combinados.

[Ejecutar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_02_comillas_j2.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

#### 1.8.4 Booleanos (Tipos Lógicos)

Una variable de tipo `boolean` almacena exclusivamente uno de dos valores posibles: `true` (verdadero) o `false` (falso). Es la base para la toma de decisiones lógicas:

``` javascript
let clienteRegistrado = false;
let ivaIncluido = true;
```

#### 1.8.5 Conversiones entre Tipos Simples (Coerción y Parseo)

En muchas situaciones es imprescindible transformar un tipo simple en otro (por ejemplo, convertir texto recibido de un formulario o `prompt()` en un número real con el que realizar cálculos matemáticos):

| Función              | Acción                                        | Ejemplo                    | Resultado         |
|----------------------|-----------------------------------------------|----------------------------|-------------------|
| `Number(dato)`       | Convierte a número general (entero o decimal) | `Number("32.5")`           | `32.5` (número)   |
| `parseInt(cadena)`   | Parsea y extrae la parte entera               | `parseInt("42 px")`        | `42` (entero)     |
| `parseFloat(cadena)` | Parsea un número con parte fraccionaria       | `parseFloat("3.1416 rad")` | `3.1416` (real)   |
| `String(dato)`       | Convierte cualquier valor a texto             | `String(23)`               | `"23"` (cadena)   |
| `Boolean(dato)`      | Evalúa la veracidad (truthy/falsy)            | `Boolean("true")`          | `true` (booleano) |

##### Aplicación directa con prompt()

Todo lo introducido por un usuario en un `prompt()` llega a JavaScript como **cadena de texto**. Si el usuario escribe `"32"` y queremos sumarle 5, haríamos:

``` javascript
let numeroTexto = prompt("Dime un número:");
let doble = parseInt(numeroTexto) * 2;
alert("El doble es " + doble);
```

> [!WARNING]
> **El Valor Especial: NaN (Not a Number)**
>
> Si intentamos convertir a número una cadena incompatible o realizamos una operación matemática inválida (como operar con `undefined`), JavaScript produce el valor especial `NaN`.
>
> ``` javascript
> let valorInvalido = parseInt("hola"); // Produce NaN
>
> // Comprobación con la función isNaN():
> if (isNaN(valorInvalido)) {
>     alert("El valor introducido no es numérico");
> }
> ```

#### Ejercicio 1.3: Operaciones Aritméticas con Entrada de Usuario

Crear un documento llamado `03_Operaciones_js.html` que:

1.  Pida al usuario dos números sucesivamente mediante dos llamadas a `prompt()`.
2.  Convierta las entradas a números reales con `parseFloat()`.
3.  Muestre cuatro mensajes con la suma, resta, multiplicación y división de ambos números.

[Ejecutar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_03_Operaciones_js.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

#### 1.8.6 Operadores en JavaScript

Los operadores permiten realizar cálculos, manipular variables y evaluar condiciones lógicas complejas:

##### 1.8.6.1 Asignación (=)

Guarda un valor en una variable. A la izquierda siempre figura el identificador, y a la derecha el valor o expresión evaluada:

``` javascript
let numero1 = 3;
let numero2 = 4;
numero1 = 5;        // Ahora numero1 vale 5
numero1 = numero2;  // Ahora numero1 vale 4
```

##### 1.8.6.2 Incremento y Decremento (++ / --)

Aumentan o disminuyen en una unidad el valor de una variable numérica. **La posición del operador cambia el resultado devuelto en la expresión:**

``` javascript
let a = 1;
console.log(a++); // Imprime 1 y luego incrementa "a" (ahora a vale 2)
console.log(++a); // Incrementa "a" primero (vale 3) y luego imprime 3
```

##### 1.8.6.3 Operadores Lógicos (!, &&, \|\|)

Operan sobre valores booleanos y devuelven siempre un resultado booleano (`true` o `false`):

##### Negación (!)

Invierte el valor de verdad:

- `!true` \$ ightarrow\$ `false`
- `!false` \$ ightarrow\$ `true`

##### AND Lógico (&&)

Solo es `true` si ambos lo son:

- `true && true` \$ ightarrow\$ `true`
- `true && false` \$ ightarrow\$ `false`
- `false && ...` \$ ightarrow\$ `false`

##### OR Lógico (\|\|)

Es `true` si al menos uno lo es:

- `true || false` \$ ightarrow\$ `true`
- `false || true` \$ ightarrow\$ `true`
- `false || false` \$ ightarrow\$ `false`

##### 1.8.6.7 Operadores Aritméticos y Coerción de Tipos

Incluyen suma (`+`), resta (`-`), multiplicación (`*`), división (`/`) y módulo (`%`, resto de la división entera):

``` javascript
// Módulo (%)
let r1 = 10 % 5; // 0 (división exacta)
let r2 = 9 % 5;  // 4 (resto de 9 / 5)

// Coerción aritmética automática de JavaScript:
console.log(4 * 6);                // 24
console.log("24" / 12);            // 2 (convierte "24" a número)
console.log("42" * true);           // 42 (true se convierte en 1)
console.log("42" * false);          // 0 (false se convierte en 0)
console.log("42" - null);           // 42 (null se convierte en 0)
console.log("42" * undefined);      // NaN
console.log("Hello " * "world!");    // NaN
console.log(13 * 10 - "12");       // 118

// Asignación compuesta:
let n = 5;
n += 3; // 8
n -= 1; // 7
n *= 2; // 14
n /= 2; // 7
n %= 4; // 3
```

##### 1.8.6.8 Operadores Relacionales (== vs ===)

Comparan dos operandos y devuelven un booleano. La diferencia fundamental en JavaScript radica entre igualdad abstracta e igualdad estricta:

| Operador      | Comparación                     | Diferencia de Tipo                                                                     |
|---------------|---------------------------------|----------------------------------------------------------------------------------------|
| `==` / `!=`   | Igualdad / Desigualdad débil    | No tiene en cuenta los tipos: convierte automáticamente los datos antes de comparar.   |
| `===` / `!==` | Igualdad / Desigualdad estricta | **Comprueba valor y tipo idénticos**. Si difiere el tipo, devuelve falso directamente. |

``` javascript
console.log(3 == "3");             // true (valores equivalentes tras conversión)
console.log(3 === "3");            // false (uno es Number y el otro String)
console.log(3 != "3");             // false
console.log(3 !== "3");            // true

// Reglas especiales del lenguaje:
console.log(null == undefined);     // true (regla especial de JavaScript)
console.log(null === undefined);    // false (tipos distintos)
console.log(0 == false);            // true
console.log(0 === false);           // false
console.log([] >= false);           // true
console.log({} >= false);           // false
```

### Estructuras de Control de Flujo {#sec1-9}

Las estructuras de control permiten alterar la ejecución lineal de un script para tomar decisiones dinámicas y repetir secuencias de código según el estado de las variables.

#### 1.9.1 Estructura if

Evalúa una condición lógica entre paréntesis. Si el resultado es `true`, se ejecutan las sentencias encerradas entre las llaves `{ ... }`:

``` javascript
let mostrarMensaje = true;
if (mostrarMensaje === true) {
    alert("Hola Mundo");
}
```

> [!WARNING]
> **¡Cuidado!**
>
> El fallo más recurrente en principiantes es confundir el operador de asignación (`=`) con el de comparación (`==` o `===`).

#### 1.9.2 Estructura if...else

Permite bifurcar en dos caminos excluyentes: si la condición es cierta se ejecuta el primer bloque, y si es falsa se ejecuta el bloque posterior a `else`:

``` javascript
let edad = 17;
if (edad >= 18) {
    alert("Acceso permitido: mayor de edad.");
} else {
    alert("Acceso denegado: debes ser mayor de 18 años.");
}
```

#### 1.9.3 Estructura switch

Especialmente útil cuando una misma variable debe compararse frente a múltiples valores concretos, evitando una cadena excesiva de `else if`:

``` javascript
let metodoPago = "tarjeta";

switch (metodoPago) {
    case "efectivo":
        console.log("Pagará en la entrega.");
        break;
    case "tarjeta":
        console.log("Conectando con la pasarela bancaria...");
        break;
    case "bizum":
        console.log("Introduce tu número de teléfono móvil.");
        break;
    default:
        console.log("Método de pago no reconocido.");
}
```

#### 1.9.4 Estructura for

Estructura de bucle clásica gobernada por tres partes: `for (inicialización; condición; actualización)`. Se repite mientras la condición sea verdadera:

``` javascript
let limit = 5;
for (let i = 1; i <= limit; i++) {
    console.log(i); // Imprime: 1 2 3 4 5
}

// Recorrido clásico de un Array con for:
let dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"];
for (let i = 0; i < dias.length; i++) {
    console.log(dias[i]);
}
```

#### 1.9.5 Estructura while

Evalúa la condición antes de cada repetición. Si la condición es falsa desde el principio, el bloque **no se ejecutará ninguna vez**:

``` javascript
// Suma acumulada de los números menores o iguales a 5 (1 + 2 + 3 + 4 + 5 = 15):
let resultado = 0;
let numero = 5;
let i = 1;

while (i <= numero) {
    resultado += i; // Equivale a: resultado = resultado + i;
    i++;            // Imprescindible actualizar la variable de control para evitar bucle infinito
}
alert("Suma acumulada: " + resultado);
```

#### 1.9.6 Estructura do...while

A diferencia del bucle anterior, la condición se comprueba al final, por lo que **las instrucciones se ejecutan siempre al menos una vez**. Es obligatorio terminar con punto y coma: `while (condición);`.

``` javascript
// Cálculo del factorial de 5 (5! = 5 * 4 * 3 * 2 * 1 = 120):
let factorial = 1;
let n = 5;

do {
    factorial *= n;
    n--;
} while (n > 0);

alert("El factorial es: " + factorial);
```

#### 1.9.7 Sentencias break y continue

Permiten manipular el flujo normal de cualquier bucle (for, while o do..while):

##### break (Interrupción Definitiva)

Termina abruptamente el bucle y traslada el control a la siguiente línea externa:

``` javascript
for (let val = 1; val <= 5; val++) {
    if (val === 3) {
        break; // Se detiene al llegar a 3
    }
    console.log(val); // Imprime: 1, 2
}
```

##### continue (Salto de Iteración)

Omite el resto del cuerpo en la vuelta actual y salta de inmediato a la siguiente:

``` javascript
for (let val = 1; val <= 5; val++) {
    if (val === 3) {
        continue; // Se salta el 3
    }
    console.log(val); // Imprime: 1, 2, 4, 5
}
```

### Boletín Oficial de Ejercicios del Tema 1 {#sec-ejercicios}

[Ver Catálogo Completo (43)](/ud05-javascript/ud05-practicas/#p-07)

A continuación se presentan los ejercicios prácticos planteados en el manual oficial del Tema 1, con acceso inmediato a sus soluciones ejecutables y código fuente:

Ejercicio 1.1

Separación de lógica en `codigo.js`, visualización secuencial de mensajes con `alert()`, inclusión de comentarios y bloque `<noscript>`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_01.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 1.2

Almacenar mensajes en variable e incluir comillas simples, comillas dobles y saltos de línea mediante caracteres de escape (`'`, `"`, ` `).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_02_comillas_j2.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 1.3

Petición interactiva de dos números con `prompt()`, parseo a decimal con `parseFloat()` y cálculo de suma, resta, producto y cociente.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_03_Operaciones_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 1.4

Calcular la suma acumulada del 1 al 5 (\$1+2+3+4+5 = 15\$) implementando sucesivamente las tres variantes de bucles: `for`, `while` y `do...while`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_04_sumaAcumulada_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 1.5

Pedir un número N al usuario con `prompt()` y calcular la suma acumulada de 1 a N, mostrando el resultado formateado en la página con `document.write()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_05_sumaAcumulada2_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 1.6

Cálculo del factorial de un número entero (\$n! = n imes (n-1) imes \dots imes 1\$) utilizando bucles `for`, `while` y `do...while`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t1_06_factorial_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t1_introduccion.pdf)

> [!TIP]
> **La consola es tu mejor amiga.** Pulsa F12 y mira la pestaña Consola antes de tocar nada: un error en rojo detiene el resto del script e indica el fichero y la línea.

## 2. Funciones y Modularidad {#t-02}

Estructuración modular de aplicaciones en {{< g "javascript" "JavaScript" >}}: creación de funciones, paso de argumentos, valores predeterminados en ES6, retornos de datos, ámbito de variables (local vs global), modo estricto, métodos predefinidos (String, Math, Date), funciones anónimas, expresiones lambda (arrow functions) y carga de múltiples archivos externos.

### Definición de Funciones {#sec2-1}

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

> [!NOTE]
> **Hoisting de funciones**
>
> En JavaScript tradicional con declaraciones `function`, el orden en el que se definen las funciones es indiferente: el motor las eleva (hoisting) en la fase de análisis, por lo que pueden invocarse antes o después de la línea donde están declaradas.

### Uso de Parámetros {#sec2-1-1}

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

> [!NOTE]
> **Nomenclatura Camel Case**
>
> En JavaScript es convención estándar que tanto los nombres de funciones como de variables comiencen en minúscula y cada palabra sucesiva inicie en mayúscula (ejemplo: `sumaDatos`, `calcularPrecioTotal`, `nombreUsuario`).

#### Ejercicio 2.1: Cuatro Operaciones Básicas con Parámetros

Crear un documento llamado `01_operaciones_funcion_js.html` con cuatro párrafos en HTML: *"Suma"*, *"Resta"*, *"Multiplicación"* y *"División"*.

- Definir cuatro funciones (`sumar`, `restar`, `multiplicar`, `dividir`) que reciban dos números como parámetro.
- Vincular cada párrafo mediante `onclick` para que al pulsar se llame a la función correspondiente pasándole los números deseados.

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_01_operaciones_funcion_js.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

### Número de Parámetros y Parámetros por Defecto {#sec2-1-2}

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

> [!WARNING]
> **Regla de diseño**
>
> Los parámetros con valores por defecto deben colocarse siempre **al final de la lista** de parámetros, para no alterar la correspondencia de los argumentos obligatorios.

### Tipo de Retorno (Sentencia return) {#sec2-1-3}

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_02_calcular_precio_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### Ejercicio 2.3: Tabla de Multiplicar Dinámica

Página `03_tabla_multiplicar_js.html` que solicita un número del 1 al 10 en bucle hasta ser válido y, mediante una función, escribe la tabla en el HTML como lista no ordenada (`<ul>`).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_03_tabla_multiplicar_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Variables Locales, Globales y Modo Estricto {#sec2-1-4}

El **ámbito (scope)** define en qué regiones del código es accesible una variable:

##### Variables Locales (Block Scope)

Una variable declarada con `let` o `const` dentro de una función o bloque `{ ... }` solo existe dentro de dicho bloque. Fuera de él, no es accesible. Si coincide de nombre con una variable global, la local prevalece (sombreado).

##### Variables Globales

Una variable declarada en el cuerpo principal del script (fuera de cualquier función) es global y accesible por todas las funciones de la página.

> [!NOTE]
> **Modo Estricto ('use strict')**
>
> Si en JavaScript estándar asignamos un valor a una variable que nunca fue declarada con `let`, `const` o `var`, el motor crea automáticamente una variable global, lo que provoca fugas de memoria y errores sutiles. Para evitarlo, activamos el modo estricto al inicio del archivo:
>
> ``` javascript
> 'use strict';
>
> numero = 10; // ¡ReferenceError! En modo estricto obliga a usar let o const
> ```

### Funciones Predefinidas Útiles (Strings, Math, Date) {#sec2-2}

JavaScript proporciona métodos y utilidades integrados para simplificar las tareas cotidianas sobre textos, números y fechas:

#### 2.2.1 Manejo de Cadenas de Texto (String)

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_04_ejercicio_strings_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### 2.2.2 Funciones Matemáticas (Objeto Math)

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

#### 2.2.3 Gestión de Fechas (Objeto Date)

``` javascript
let fechaActual = new Date();                      // Fecha y hora exactas del sistema
let fechaEspecifica = new Date(2026, 3, 4);          // 4 de abril (mes 3, enero es 0)
let fechaIso = new Date("2026-04-04");              // A partir de cadena ISO
let milisegundos = Date.now();                       // Milisegundos transcurridos desde 01/01/1970
let formateada = fechaEspecifica.toLocaleDateString(); // Formato local: "4/4/2026"
```

### Opciones Avanzadas: Funciones Anónimas y Arrow Functions {#sec2-3}

#### 2.3.1 Funciones Anónimas

Son funciones que carecen de nombre identificador. Habitualmente se asignan a una variable o se pasan como argumento inmediato a callbacks:

``` javascript
let suma = function(n1, n2) {
    return n1 + n2;
};

console.log(suma(4, 3)); // 7
```

#### 2.3.2 Funciones Lambda o Arrow Functions (=\>)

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_05_ejercicio_lambdas_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### 2.3.3 Carga de Múltiples Archivos Fuente

En proyectos grandes es una buena práctica modularizar el código dividiéndolo en varios archivos independientes:

``` html
<script src="utilidades.js"></script>
<script src="validaciones.js"></script>
<script src="aplicacion.js"></script>
```

> [!WARNING]
> **Conflicto de nombres**
>
> Si dos archivos definen una función con el mismo nombre, **prevalece siempre la del último script cargado** en el documento HTML.

### Boletín Oficial de Ejercicios del Tema 2 (10 Ejercicios) {#sec-ejercicios}

[Catálogo Global](/ud05-javascript/ud05-practicas/#p-07)

Ejercicios del 2.6 al 2.10 planteados en el manual oficial del Tema 2:

Ejercicio 2.6

Función `esParImpar(n)` que determina si un número entero es par o impar devolviendo *"N es par"* o *"N es impar"*.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_06_par_impar3_1.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 2.7

Función que analiza una cadena e informa si está formada exclusivamente por mayúsculas, solo por minúsculas o por una mezcla de ambas.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_07_mayus_minus_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 2.8

Algoritmo de palíndromos: determina si una palabra o frase se lee exactamente igual de izquierda a derecha prescindiendo de espacios (ej. *"ana"*).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_08_palindromo_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 2.9

Pide dos números y un modo de visualización (LISTA o TABLA), generando la tabla de multiplicar desde el primer valor hasta el segundo.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_09_tabla_multiplicar_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 2.10

1\) Función `pathObtenerCarpetas(path)` para desglosar rutas Unix (`"./usr/bin/temp"`) en Array mediante `split('/')`.  
2) Función `reemplazar(texto, patron)` case-insensitive para eliminar todas las apariciones de una palabra dada.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t2_10_ejercicio_strings_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t2_funciones.pdf)

## 3. Gestión de Arrays y Datos Complejos {#t-03}

Estructuras de datos dinámicas en {{< g "javascript" "JavaScript" >}}: colecciones indexadas (Arrays), paso por referencia en memoria, bucles iterativos (for, for..in, for..of), operaciones mutadoras (push, unshift, pop, shift, splice), ordenación con sort y comparador personalizado, métodos funcionales (map, filter, every, some, forEach) y objetos literales.

### Manipulación Básica de Arrays en JavaScript {#sec3-1}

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

> [!NOTE]
> **Posiciones no correlativas y huecos vacíos**
>
> Si asignamos un valor a un índice muy superior (por ejemplo `a[10] = "Fin"` en un array vacío), JavaScript crea las posiciones intermedias asignándoles el valor `undefined`.

### Arrays y Paso por Referencia en Memoria {#sec3-1-1}

Existe una diferencia crucial entre variables primitivas y arrays en cuanto a su asignación en memoria:

{{< ilustra id="ud05-referencia" alt="Con un número, b = a copia el valor y al cambiar b, a no cambia. Con un array, copia = original hace que las dos variables apunten al mismo array: si se cambia una, se ve en las dos." pie="Un número se copia. Un array se comparte: las dos variables señalan la misma lista." >}}

##### Copia por Valor (Tipos Simples)

Al asignar un número o texto a otra variable, se copia su valor de forma independiente:

``` javascript
let a = 3;
let b = a;
b = 4;
console.log(a); // Sigue valiendo 3
```

##### Paso por Referencia (Arrays y Objetos)

Al asignar un array a otra variable, ambas apuntan a la **misma dirección de memoria**:

``` javascript
let datos = [1, 2, 3, 4];
let datos2 = datos; // Misma referencia
datos2[0] = 10;
console.log(datos);  // [10, 2, 3, 4] ¡Afectado!
```

> [!NOTE]
> **Clonación real (Shallow Copy)**
>
> Para crear una copia independiente de un array y evitar mutaciones no deseadas, podemos usar el operador spread de ES6: `let copia = [...datos];` o el método `datos.slice()`.

### Estructuras de Recorrido de Arrays {#sec3-2}

Para iterar secuencialmente sobre los elementos de un array disponemos de tres sintaxis principales:

##### 1. Bucle for Clásico

Control total mediante el índice numérico y la propiedad `.length`:

``` javascript
for (let i = 0; i < lista.length; i++) {
    console.log(lista[i]);
}
```

##### 2. Bucle for..in

Itera sobre los **índices o claves** de la colección:

``` javascript
for (let indice in lista) {
    console.log(lista[indice]);
}
```

##### 3. Bucle for..of (ES6)

Itera directamente sobre los **valores** (sintaxis más limpia):

``` javascript
for (let valor of lista) {
    console.log(valor);
}
```

### Operaciones Esenciales y Métodos Mutadores {#sec3-3}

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

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_01_arrays_js.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

### Ordenación de Arrays (Método sort) {#sec3-4}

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

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_02_arrays_ordenacion_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Operaciones Funcionales Avanzadas {#sec3-4-1}

JavaScript incorpora métodos funcionales que reciben funciones callback o lambdas para transformar, filtrar y validar colecciones:

| Método        | Propósito                                                 | Resultado Devuelto | Ejemplo con Arrow Function                 |
|---------------|-----------------------------------------------------------|--------------------|--------------------------------------------|
| `every(cb)`   | Comprueba si **todos** los elementos cumplen la condición | Booleano           | `datos.every(n => n % 2 === 0);`           |
| `some(cb)`    | Comprueba si **al menos uno** cumple la condición         | Booleano           | `datos.some(n => n > 10);`                 |
| `forEach(cb)` | Ejecuta una acción sobre cada elemento (recorrido)        | `undefined`        | `datos.forEach(n => console.log(n));`      |
| `filter(cb)`  | Filtra y devuelve los elementos que cumplen el predicado  | Nuevo Array        | `let mayores = datos.filter(n => n > 10);` |
| `map(cb)`     | Transforma cada elemento devolviendo una nueva colección  | Nuevo Array        | `let dobles = datos.map(n => n * 2);`      |

{{< ilustra id="ud05-map-filter" alt="El array 1, 2, 3, 4. filter con la condición número par deja 2 y 4. map con multiplicar por 10 da 10, 20, 30 y 40. reduce con la suma da un solo valor, 10." pie="filter quita elementos, map los cambia uno a uno y reduce los convierte en un solo valor." >}}

#### Ejercicio 3.3: Comprobar Múltiplos con every()

En `03_funciones_arrays_js.html`, función que recibe un array y un número (valor por defecto 2) y determina si todos los elementos son múltiplos de dicho divisor usando `every()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_03_funciones_arrays_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### Ejercicio 3.4: Encadenamiento filter() y map()

En `04_funciones_arrays_js.html`, a partir de un array numérico con positivos y negativos, filtrar únicamente los positivos y transformarlos para almacenar sus cuadrados con lambdas.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_04_funciones_arrays_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Objetos Literales en JavaScript {#sec3-5}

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

### Boletín Oficial de Ejercicios del Tema 3 (10 Ejercicios) {#sec-ejercicios}

[Catálogo Global](/ud05-javascript/ud05-practicas/#p-07)

Ejercicios del 3.5 al 3.10 planteados en el manual oficial del Tema 3:

Ejercicio 3.5

Array con datos de personas, ordenación ascendente por nombre mediante `localeCompare()` y visualización en el documento.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_05_objetos_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 3.6

Array de números enteros y función con `array.every()` que devuelve si todos los elementos son pares.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_06_funciones_arrays_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 3.7

Array de nombres de alumnos ordenado alfabéticamente y mostrado numerado en pantalla mediante recorrido con `forEach()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_07_arrays_foreach_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 3.8

Función que recibe un array numérico y devuelve un nuevo array filtrado que contiene exclusivamente los números pares usando `filter()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_08_arrays_filter_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 3.9

Función `arrayContieneValor(array, valor)` que devuelve la posición del elemento si existe en la colección, o -1 en caso contrario.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_09_arrays_buscar_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 3.10

Algoritmo oficial del DNI: validar rango numérico, calcular el resto módulo 23 para indexar en el array de letras y contrastar con la letra introducida.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t3_10_calculoDNI_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t3_arrays.pdf)

## 4. Acceso y Manipulación del DOM y BOM {#t-04}

Interacción con el entorno del navegador (BOM: objeto window, temporizadores setTimeout y setInterval) y control programático de la página web ({{< g "dom" "DOM" >}}: árbol de nodos, selectores clásicos y modernos con querySelector/querySelectorAll, creación, clonación, inserción y borrado de elementos dinámicos, y manipulación en tiempo real de clases y estilos {{< g "css" "CSS" >}}).

### Introducción: BOM y DOM {#sec4-1}

{{< g "javascript" "JavaScript" >}} se ejecuta normalmente incrustado dentro de un navegador sobre una página web. Esta arquitectura le permite interactuar directamente con dos modelos de objetos fundamentales:

##### BOM (Browser Object Model)

Representa el entorno del navegador propiamente dicho: dimensiones de la pantalla, barra de direcciones URL, historial de navegación, alertas y temporizadores asíncronos. Su objeto raíz es `window`.

##### DOM (Document Object Model)

Representa la página HTML en sí como un árbol estructurado de nodos jerárquicos (etiquetas, atributos y textos). Permite inspeccionar, añadir, modificar o borrar elementos en caliente. Su objeto raíz es `document`.

### Elementos Principales del BOM (Objeto window) {#sec4-2}

El objeto global `window` engloba todas las APIs del navegador. De él cuelgan objetos especializados:

| Subobjeto   | Finalidad                                                 | Ejemplo de Código                                  |
|-------------|-----------------------------------------------------------|----------------------------------------------------|
| `screen`    | Dimensiones físicas y resolución de pantalla del usuario. | `console.log(screen.width + "x" + screen.height);` |
| `location`  | Consulta y redirección de la URL actual.                  | `location.href = "https://iessanvicente.com";`     |
| `history`   | Pila de navegación hacia adelante o hacia atrás.          | `history.back(); // Equivale al botón Atrás`       |
| `navigator` | Datos del navegador, idioma del sistema y capacidades.    | `console.log(navigator.userAgent);`                |
| `document`  | El contenido visual de la página web cargada.             | `document.title = "Nuevo Título";`                 |

### Temporizadores Asíncronos: setTimeout y setInterval {#sec4-2-1}

Una de las utilidades más prácticas del BOM es programar ejecuciones temporizadas en milisegundos (\$1 ext{ segundo} = 1000 ext{ ms}\$):

{{< ilustra id="ud05-temporizadores" alt="setTimeout de 1000 milisegundos ejecuta la función una sola vez, al cabo de un segundo. setInterval la ejecuta cada segundo hasta que se llama a clearInterval." pie="Una vez o una y otra vez: cada campana es una llamada a la función." >}}

##### setTimeout (Ejecución Única)

Ejecuta la función indicada **una sola vez** tras el retardo:

``` javascript
setTimeout(() => {
    console.log("Pasaron 3 segundos");
}, 3000);
```

##### setInterval (Ejecución Periódica)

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

### Exploración del Árbol DOM {#sec4-3}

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

{{< ilustra id="ud05-dom" alt="Árbol DOM con document, body, un h1 y una lista ul con dos elementos li. Desde ul: parentNode sube a body, children baja a los li, y desde el primer li, nextElementSibling pasa al segundo." pie="Desde la lista en verde: hacia arriba, el padre; hacia abajo, los hijos; de lado, los hermanos." >}}

#### Ejercicio 4.1: Exploración Clásica del DOM

En `01_pruebaDOM_js.html`, a partir de un texto con enlaces distribuido en tres párrafos, mostrar mediante `alert()`:

1.  El número total de enlaces (`<a>`) existentes en toda la página.
2.  La dirección a la que apunta el primer enlace (propiedad `href`).
3.  El número de enlaces situados exclusivamente dentro del tercer párrafo (`id="p3"`).

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_01_pruebaDOM_js.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

### Selectores Modernos: querySelector y querySelectorAll {#sec4-3-2}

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_02_pruebaDOM2_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Manipulación Dinámica: Crear, Insertar y Borrar Nodos {#sec4-3-3}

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_03_pruebaDOM2_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### Ejercicio 4.4: Modificación de Estilos CSS

En `04_pruebaDOM.html`, modificar los estilos en caliente mediante JavaScript: cambiar el fondo del primer párrafo a color amarillo (`style.backgroundColor = "yellow"`) y ocultar el segundo párrafo (`style.display = "none"`).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_04_pruebaDOM2_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Manipulación de Atributos y Estilos CSS {#sec4-3-4}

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

### Boletín Oficial de Ejercicios del Tema 4 (6 Ejercicios) {#sec-ejercicios}

[Catálogo Global](/ud05-javascript/ud05-practicas/#p-07)

Ejercicios interactivos del Tema 4 para completar:

Ejercicio 4.5

Mostrar texto completo oculto ("Seguir leyendo...") al pulsar sobre un enlace y ocultar el propio enlace mediante `muestra()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_05_pruebaDOM_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 4.6

Añadir dinámicamente nuevos elementos `<li>` numerados a una lista existente cada vez que se pulsa un botón con la función `anyade()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t4_06_pruebaDOM_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t4_dom.pdf)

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

> [!WARNING]
> **Error típico:** `Cannot read properties of null`. El script se ejecuta antes de que exista el elemento, o el selector está mal escrito. Carga el script con `defer` y revisa el `#` o el `.`.

## 5. Gestión de Eventos en JavaScript {#t-05}

Programación reactiva en el cliente: tipos de {{< g "evento" "eventos" >}} (ratón, teclado, {{< g "formulario" "formulario" >}}, carga de ventana), las 4 estrategias de manejadores (atributos inline, funciones HTML, propiedades {{< g "dom" "DOM" >}} y escuchadores addEventListener), el modelo de propagación jerárquica (Bubbling vs Capturing), el objeto event (coordenadas, teclas modificadoras, preventDefault, stopPropagation), la API Drag and Drop y la encapsulación modular con IIFE.

### Eventos y Programación Tradicional {#sec5-1}

Los programas tradicionales ejecutan una secuencia estricta de instrucciones una tras otra de principio a fin. En el desarrollo web, las aplicaciones necesitan reaccionar en tiempo real a las acciones impredecibles del usuario (hacer clic, arrastrar, mover el ratón, teclear) o a cambios de estado del documento (finalización de carga, redimensionamiento).

Este paradigma se denomina **programación dirigida por eventos (event-driven programming)**. Un evento es una notificación emitida por el navegador a la que podemos suscribir una función manejadora (*event handler* o *listener*) para que ejecute una respuesta inmediata.

### Principales Familias de Eventos {#sec5-2}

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

### Estrategias para Vincular Manejadores de Eventos {#sec5-3}

A lo largo de la historia de {{< g "javascript" "JavaScript" >}} se han utilizado cuatro métodos para asociar código a un evento:

##### 1. Atributo HTML Directo

Código incrustado en el HTML. *Muy desaconsejado* por ensuciar el marcado:

``` html
<button onclick="alert('Hola');">Pulsar</button>
```

##### 2. Atributo HTML llamando a Función

Separa la función pero sigue ensuciando el HTML con atributos `on...`:

``` html
<div onmouseenter="cambiar(this)">...</div>
```

##### 3. Propiedad del Objeto DOM

HTML limpio, pero solo admite **un único manejador** (el último asignado sobreescribe al anterior):

``` javascript
let btn = document.getElementById("btn1");
btn.onclick = function() { ... };
```

##### 4. Escuchadores con addEventListener (Estándar Profesional)

Permite múltiples escuchadores independientes sobre un mismo evento, separar capas y definir fases:

``` javascript
btn.addEventListener('click', function(e) {
    this.classList.toggle("activo");
});
```

#### Ejercicio 5.1: Hover Dinámico en Imágenes

En `01_eventos_imagenes_js.html`, tres imágenes de 100x100px. Al entrar con el ratón (`mouseenter`) escalar a 200x200px con borde rojo de 3px, restableciendo el tamaño al salir (`mouseleave`).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_01_eventos_imagenes_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### Ejercicio 5.2: Foco y Desenfoque en Formularios

En `02_eventos_form_js.html`, al entrar en un input (`focus`) pintar el fondo de amarillo; al salir (`blur`), si está vacío pintarlo de rojo y si contiene texto dejarlo en blanco.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_02_eventos_form_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Propagación Jerárquica: Bubbling vs Capturing {#sec5-4-1}

Dado que los elementos del DOM están anidados unos dentro de otros (por ejemplo: `<div> > <p> > <img>`), cuando se pulsa sobre la imagen el evento se propaga por toda la jerarquía de ancestros:

##### Bubbling (Burbujeo - Por Defecto)

El evento sube como una burbuja desde el elemento **más específico** (la imagen) hacia el contenedor más general (`p` y luego `div`):

``` javascript
elem.addEventListener("click", fn); // 3er parámetro false
```

##### Capturing (Captura)

El evento baja desde el ancestro **más general** hacia el objetivo concreto, activando el 3er parámetro en `true`:

``` javascript
elem.addEventListener("click", fn, true);
```

#### Ejercicio 5.3: Demostración de Bubbling y Capturing

En `03_bubbling_capturing_js.html`, diseñar un contenedor con un párrafo y una imagen anidados. Comprobar cómo se disparan los mensajes en orden de burbujeo (hijo a padre) o en orden de captura (padre a hijo).

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_03_bubbling_capturing_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### El Objeto Event (Información de la Interacción) {#sec5-4-2}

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

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_04_info_eventos_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### API Nativa de Arrastrar y Soltar (Drag & Drop) {#sec5-4-3}

{{< g "html5" "HTML5" >}} y JavaScript proporcionan una API nativa para arrastrar elementos en la pantalla sin librerías externas:

1.  El elemento arrastrable debe tener el atributo `draggable="true"`.
2.  En el evento `dragstart`, guardamos el identificador del elemento en `e.dataTransfer.setData("id", e.target.id)`.
3.  En el contenedor de destino, escuchamos `dragover` y llamamos a `e.preventDefault()` para permitir soltar.
4.  En el evento `drop`, recuperamos el dato con `e.dataTransfer.getData("id")` y añadimos el nodo con `appendChild`.

#### Ejercicio 5.5: Juego de Arrastrar Logos de Navegadores

En `05_drag_drop_js.html`, arrastrar los iconos de navegadores (Chrome, Firefox, Safari, Edge) a sus casillas correspondientes y comprobar aciertos con un botón.

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_05_drag_drop_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Encapsulación de Código y Patrón IIFE {#sec5-4-4}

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

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_06_info_eventos_iife_js.html) [Solución](/ud05-javascript/ud05-practicas/)

#### Ejercicio 5.7: Acordeón Plegable con Enlaces

En `07_eventos_js.html`, alternar la visibilidad de bloques de texto (mostrar/ocultar) al hacer clic repetidamente sobre sus respectivos enlaces.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_07_eventos_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Boletín Oficial de Ejercicios del Tema 5 (7 Ejercicios) {#sec-ejercicios}

[Catálogo Global](/ud05-javascript/ud05-practicas/#p-07)

Colección oficial de ejercicios sobre interactividad, propagación, inspección de eventos y Drag and Drop:

Ejercicio 5.1

Hover dinámico: escalar imágenes al entrar el ratón (`mouseenter`) y restablecerlas al salir (`mouseleave`).

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_01_eventos_imagenes_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.2

Eventos `focus` y `blur`: alternar colores de fondo según si el usuario rellena o deja vacío el control.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_02_eventos_form_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.3

Demostración de propagación jerárquica: comparar el orden de eventos en fase de burbujeo vs captura.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_03_bubbling_capturing_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.4

Inspección del objeto Event: mostrar coordenadas X/Y del ratón y código de caracteres tecleados.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_04_info_eventos_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.5

API Drag and Drop: arrastrar y soltar iconos de navegadores en sus casillas destino comprobando aciertos.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_05_drag_drop_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.6

Encapsulación con funciones autoejecutables (IIFE) para blindar el ámbito local y evitar colisiones.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_06_info_eventos_iife_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 5.7

Acordeón de contenidos interactivo: alternar visibilidad (mostrar/ocultar) al pulsar repetidamente sobre enlaces de sección.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t5_07_eventos_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t5_eventos.pdf)

> [!WARNING]
> **Error típico:** `addEventListener("click", saludar())`. Con paréntesis, la función se ejecuta al cargar la página. Pásala sin ellos: `saludar`.

## 6. Validación de Formularios en el Cliente {#t-06}

Control de integridad de datos en el navegador antes del envío al servidor: acceso a controles mediante nombres o ID, comprobación de campos de texto, casillas de verificación (checkbox), grupos de radio y listas desplegables (select), expresiones regulares avanzadas (RegEx), interceptación de envíos con preventDefault, la API nativa Constraint Validation de {{< g "html5" "HTML5" >}} (setCustomValidity, validity object) y feedback visual con pseudo-clases {{< g "css" "CSS" >}} y {{< g "bootstrap" "Bootstrap" >}} 5.

### Validación Tradicional en el Cliente {#sec6-1}

Una de las razones históricas fundamentales que motivaron la creación de {{< g "javascript" "JavaScript" >}} fue la necesidad de **validar la información de los {{< g "formulario" "formularios" >}} directamente en el navegador** antes de enviarla a través de la red al servidor.

Al validar en el cliente evitamos enviar peticiones erróneas que sobrecarguen el backend, ahorramos ancho de banda y ofrecemos una respuesta instantánea al usuario sin recargar la página.

> [!NOTE]
> **Regla de oro de seguridad web**
>
> La {{< g "validacion" "validación en el cliente" >}} con JavaScript y HTML5 está orientada a la *experiencia de usuario (UX)*. Sin embargo, un usuario malintencionado puede saltársela fácilmente desactivando JavaScript o enviando peticiones directas vía cURL/Postman. Por tanto, **todo dato debe ser revalidado obligatoriamente en el servidor (backend)** antes de guardarlo en base de datos.

### Acceso a los Datos del Formulario {#sec6-1-1}

Existen dos formas estándar de acceder a los controles de un formulario desde JavaScript:

##### 1. Mediante atributos name

Acceso directo a través de la jerarquía de propiedades del objeto `document`:

``` javascript
let f = document.miFormulario;
let inputEmail = f.email;
```

##### 2. Mediante getElementById o querySelector

Acceso unificado por identificador único del elemento en el {{< g "dom" "DOM" >}}:

``` javascript
let inputEmail = document.getElementById("email");
// O bien: document.querySelector("#email");
```

### Consulta y Comprobación de Valores según el Tipo de Control {#sec6-1-2}

Cada elemento interactivo presenta peculiaridades para leer su estado:

##### Campos de Texto (text, email, password, textarea)

Se consulta la propiedad `.value` (cadena de texto) para verificar si está vacía o nula:

``` javascript
let campo = document.miForm.login;
if (campo.value.trim() === "") {
    alert("El login es obligatorio.");
}
```

##### Casillas Checkbox y Botones de Radio

Disponen de la propiedad booleana `.checked` (indica `true` si está marcada). En grupos de radio con el mismo nombre, se recorre la colección:

``` javascript
// Checkbox individual:
if (document.miForm.casado.checked) {
    console.log("Estado civil: Casado");
}

// Grupo de radio buttons con el mismo name:
let radios = document.miForm.horario;
for (let r of radios) {
    if (r.checked) {
        console.log("Horario seleccionado: " + r.value);
    }
}
```

##### Listas Desplegables (\<select\>)

Se utiliza la propiedad `.selectedIndex` (índice numérico de la opción elegida) o directamente `select.value`:

``` javascript
let combo = document.getElementById("operador");
if (combo.selectedIndex === 0) {
    alert("Debe seleccionar un operador válido.");
} else {
    let opcionElegida = combo.options[combo.selectedIndex];
    console.log(opcionElegida.text + " -> " + opcionElegida.value);
}
```

#### Ejercicio 6.1: Lectura Integral de Controles de Formulario

En `01_form_js.html`, crear un formulario con campos de texto (login), número (nhijos), checkbox (info), radio buttons (horario: Mañana, Tarde, Noche) y lista select (operador: Movil1, Taronje, Hablafone, Roigo).

Al pulsar un botón normal (tipo button) llamado Enviar, ejecutar `mostrarInformacion()` para volcar en un `<div id="salida">` cada una de las opciones seleccionadas, rellenando con `0` los hijos si quedó vacío.

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_01_form_js.html) [Ver Código Resuelto](/ud05-javascript/ud05-practicas/)

### Validación de Patrones con Expresiones Regulares (RegEx) {#sec6-1-3}

Las **expresiones regulares** definen patrones de coincidencia de caracteres. En JavaScript se delimitan entre barras diagonales `/patrón/` y se evalúan mediante el método `patron.test(cadena)`:

| Símbolo             | Significado                                                         | Ejemplo                                  |
|---------------------|---------------------------------------------------------------------|------------------------------------------|
| `^` / `$`           | Inicio / Fin de la cadena                                           | `/^...$/` (coincidencia exacta completa) |
| `\d` / `\D`         | Cualquier dígito numérico `[0-9]` / No dígito                       | `/\d{4}/` (exactamente 4 dígitos)        |
| `\w` / `\W`         | Carácter alfanumérico y guion bajo `[A-Za-z0-9_]` / No alfanumérico | `/\w+/` (palabra alfanumérica)           |
| `{n}` / `{min,max}` | Exactamente \$n\$ veces / Rango de repeticiones                     | `/\d{8,10}/` (entre 8 y 10 números)      |
| `+` / `*` / `?`     | Una o más veces / Cero o más / Opcional (0 o 1 vez)                 | `/https?:/` (http o https)               |
| `[A-Z]`             | Rango de caracteres entre mayúsculas                                | `/^[A-Z]{3}$/` (tres letras mayúsculas)  |

##### Patrones Comunes de Validación

``` javascript
// 1. DNI español (8 dígitos y 1 letra mayúscula):
let regexDni = /^\d{8}[A-Z]$/;
if (!regexDni.test(dni)) alert("DNI incorrecto.");

// 2. Código postal español (exactamente 5 dígitos):
let regexCP = /^\d{5}$/;

// 3. Teléfono (9 dígitos comenzando por 6, 7, 8 o 9):
let regexTel = /^[6789]\d{8}$/;

// 4. Correo electrónico estándar:
let regexEmail = /^[\w.-]+@([\w-]+\.)+[\w-]{2,4}$/;
```

### Interceptación del Envío Global (Evento submit) {#sec6-1-4}

Para validar todo el formulario en bloque antes de enviarlo, escuchamos el {{< g "evento" "evento" >}} `submit` sobre la etiqueta `<form>`. Si detectamos cualquier error, invocamos `e.preventDefault()` para cancelar el envío y detener la petición:

``` javascript
let formulario = document.getElementById("miFormulario");

formulario.addEventListener("submit", function(e) {
    let login = document.getElementById("login");
    
    if (login.value.trim() === "") {
        // ¡Cancelamos el envío del formulario al servidor!:
        e.preventDefault();
        alert("Error: Debe rellenar el campo login antes de enviar.");
        login.focus();
    }
});
```

#### Ejercicio 6.2: Validación Global de Envío con preventDefault

En `02_form_js.html`, interceptar el envío del formulario anterior con `submit`: verificar que el login esté relleno, el horario seleccionado y el operador elegido no sea el primer valor por defecto. Si algo falla, cancelar el envío con `e.preventDefault()` y notificar los errores.

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_02_form_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Validación Nativa HTML5 y Constraint Validation API {#sec6-2}

HTML5 incorpora validación declarativa mediante atributos en los campos (`required`, `minlength`, `maxlength`, `pattern`, `type="email"`).

La **Constraint Validation API** de JavaScript permite enlazar con dicha validación nativa a través de métodos y propiedades de los inputs:

#### Personalizar Mensajes con setCustomValidity() {#sec6-2-2}

Podemos sustituir las alertas invasivas por los globos nativos del navegador o mensajes integrados:

``` javascript
let pass1 = document.getElementById("pass1");
let pass2 = document.getElementById("pass2");

function validarCoincidenciaPassword() {
    if (pass1.value !== pass2.value) {
        pass2.setCustomValidity("Las contraseñas introducidas no coinciden.");
    } else {
        pass2.setCustomValidity(""); // Cadena vacía indica que es válido
    }
}
pass1.addEventListener("input", validarCoincidenciaPassword);
pass2.addEventListener("input", validarCoincidenciaPassword);
```

#### El Objeto input.validity

Permite inspeccionar exactamente qué restricción ha fallado:

- `validity.valueMissing`: `true` si un campo con `required` está en blanco.
- `validity.typeMismatch`: `true` si el formato no coincide (ej. email inválido en `type="email"`).
- `validity.patternMismatch`: `true` si no encaja con la RegEx del atributo `pattern`.
- `validity.valid`: `true` si cumple todas las restricciones.

#### Ejercicio 6.3: Formulario con Validación HTML5 y Estilos CSS

En `03_form_js.html`, formulario `form3` con: login obligatorio, dos contraseñas obligatorias de al menos 8 caracteres con letras y dígitos que deben coincidir exactamente, y campo email obligatorio.

Configurar mensajes personalizados con `setCustomValidity()` (sin alertas popups) y marcar en rojo los campos con error, restableciendo el fondo a blanco en cuanto el usuario vuelva a teclear (`input`).

[Probar Solución](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_03_form_js.html) [Solución](/ud05-javascript/ud05-practicas/)

### Estilos CSS y Clases Nativas de Bootstrap 5 {#sec6-2-3}

En CSS disponemos de las pseudo-clases `:required`, `:valid` e `:invalid`.

Sin embargo, en interfaces modernas con \*\*Bootstrap 5.3\*\*, la pauta ergonómica recomendada es añadir el atributo `novalidate` al formulario y gestionar las clases nativas de estado:

``` javascript
// En Bootstrap 5, alternamos las clases nativas de validación:
if (input.checkValidity()) {
    input.classList.remove("is-invalid");
    input.classList.add("is-valid");
} else {
    input.classList.remove("is-valid");
    input.classList.add("is-invalid");
}
```

> [!TIP]
> **Contenedores de feedback de Bootstrap**
>
> Junto a cada control podemos situar `<div class="invalid-feedback">Mensaje de error claro</div>` para una experiencia visual limpia, accesible y ergonómica.

### Boletín Oficial de Ejercicios del Tema 6 {#sec-ejercicios}

[Catálogo Global](/ud05-javascript/ud05-practicas/#p-07)

Colección oficial de ejercicios prácticos de validación de formularios:

Ejercicio 6.1

Acceso a todos los controles básicos de formulario: input de texto, numérico, checkbox, grupo de radio buttons y lista select.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_01_form_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 6.2

Interceptación de envío con el evento `submit` y cancelación controlada mediante `e.preventDefault()` ante datos incompletos.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_02_form_js.html) [Solución](/ud05-javascript/ud05-practicas/) Ejercicio 6.3

Integración con HTML5 y Constraint Validation: validación de contraseñas dobles y mensajes custom con `setCustomValidity()`.

[Probar](https://lorenalresusta.github.io/LM/javascript/material/ejercicios/aprendizaje/t6_03_form_js.html) [Solución](/ud05-javascript/ud05-practicas/)

##### En esta página

[Ver PDF Original](https://lorenalresusta.github.io/LM/javascript/material/t6_formularios.pdf)

{{< practicaen "ud05-javascript/ud05-practicas#p-07" "ud05-javascript/ud05-practicas#p-08" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD5](/ud05-javascript/ud05-juego/): quiz, parejas y caza de errores.
