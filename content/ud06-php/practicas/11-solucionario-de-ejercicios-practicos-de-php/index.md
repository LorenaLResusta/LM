+++
title = "11. Solucionario de Ejercicios Prácticos de PHP"
weight = 11
aliases = ["/php/archivos/10_ejercicios_r.html"]
+++

{{< repasa "ud06-php/teoria/01-primeros-pasos-con-php-y-entorno-de-servidor" "ud06-php/teoria/02-elementos-basicos-del-lenguaje-php" "ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php" "ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php" "ud06-php/teoria/05-procesamiento-de-formularios-web-con-php" "ud06-php/teoria/06-redirecciones-http-e-inclusiones-modulares" "ud06-php/teoria/07-persistencia-de-estado-cookies-y-sesiones-en-php" "ud06-php/teoria/08-comunicacion-asincrona-frontend-backend-ajax-y-jso" "ud06-php/teoria/09-programacion-orientada-a-objetos-en-php-poo" "ud06-php/teoria/10-acceso-a-bases-de-datos-relacionales-con-pdo" >}}

## Filtrar por Tema Didáctico

## Instalación y puesta en marcha del entorno XAMPP {#exercisesContainer}

[Ver en Teoría](../../ud06-php/teoria/01-primeros-pasos-con-php-y-entorno-de-servidor/#ej_00_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Descarga e instala XAMPP en tu ordenador. Abre el *manager* y pon en marcha Apache y MySQL para comprobar que arrancan satisfactoriamente. Intenta acceder a la página de inicio (típicamente *http://localhost*, si no has tenido que cambiar el puerto por defecto).
>
> Después, crea la carpeta *prueba* dentro de la carpeta *htdocs* y añade dentro un archivo *index.html* con un mensaje de bienvenida. Prueba a acceder a dicha página (con Apache en marcha) accediendo a *http://localhost/prueba/index.html*.

###### Solución Implementada

verificacion_xampp.sh

``` php
# 1. Comprobar que los servicios de Apache y MySQL están corriendo en el sistema:
sudo /opt/lampp/lampp status

# O si utilizas los servicios del sistema nativo:
sudo systemctl status apache2
sudo systemctl status mariadb

# 2. Abrir en el navegador para comprobar la pantalla de bienvenida:
# http://localhost/ o http://127.0.0.1/
```

###### Explicación Didáctica y Buenas Prácticas

El entorno XAMPP empaqueta Apache, MariaDB/MySQL y el intérprete {{< g "php" "PHP" >}}. Una vez iniciado el servidor web, cualquier archivo con extensión `.php` ubicado dentro de la carpeta raíz pública (`htdocs`) será procesado por el servidor antes de enviar el resultado en HTML al cliente.

## Verificación del intérprete con phpinfo() {#ej_00_2}

[Ver en Teoría](../../ud06-php/teoria/01-primeros-pasos-con-php-y-entorno-de-servidor/#ej_00_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> En la misma carpeta *htdocs/prueba* del ejercicio anterior, crea una página llamada `informacion.php` y, utilizando la instrucción `echo` de PHP que hemos visto en el ejemplo anterior, muestra algo de información sobre tí, generando algunos párrafos con formato HTML: nombre, aficiones, estudios, etc. Prueba a cargar la página (con el servidor Apache en marcha) y comprueba que el contenido se genera con el formato esperado.

###### Solución Implementada

informacion.php

``` php
<?php
/**
 * Tema 00 - Ejercicio 2
 * Archivo: htdocs/prueba/informacion.php
 * Muestra la configuración completa del entorno PHP, módulos activos y directivas.
 */
phpinfo();
?>
```

###### Explicación Didáctica y Buenas Prácticas

La función `phpinfo()` genera una página completa con información exhaustiva sobre la versión de PHP en ejecución, directivas de configuración de `php.ini`, extensiones cargadas ({{< g "pdo" "PDO" >}}, cURL, mbstring) y variables del entorno del servidor web.

## Variables, cálculo de edad y visualización con echo {#ej_01_1}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **01_elementos_basicos** en tu carpeta de documentos de Apache. En esta carpeta guardarás este ejercicio y los siguientes, ya que serán muchos y así evitamos llenar la carpeta de documentos de demasiadas subcarpetas con ejercicios cortos.
>
> Para este ejercicio, crea un documento en esta carpeta llamado **01_info_basica.php**, similar al del ejemplo anterior, pero mostrando tu nombre y tu año de nacimiento usando variables. Es decir, crearás dos variables para almacenar estos dos datos, y los mostrarás en una frase que diga “Me llamo XXXX y nací en el año YYYY”. Prueba la página en un navegador y echa un vistazo al código fuente, intentando detectar qué contenidos HTML se han generado desde PHP.

###### Solución Implementada

01_info_basica.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <h1>Página de prueba en PHP</h1>
        <?php
            $nombre = "Javier Blasco";
            $anyo = 1967;
        ?>
        <p>Me llamo <?php echo $nombre; ?> y he nacido en el año <?php echo $anyo; ?>.</p>
        <?php
            $dato="Hola";
            //unset($dato);     // La variable dato deja de existir
            $dato = "";
            if (empty($dato))
                echo "vacio";
            else
                echo "relleno"; // Diría que es cierto, porque $dato está vacía 
        ?>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

Declara variables con el prefijo `$`. Calcula la edad restando el año de nacimiento al año actual y concatena cadenas mediante el operador punto `.` o interpolando directamente dentro de comillas dobles.

## Constantes matemáticas y cálculo del área del círculo {#ej_01_2}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página en la carpeta de ejercicios llamada **02_area_circulo.php**. En ella, crea una variable `$radio` y ponle el valor 3.5. Según esa variable, calcula en otra variable el área del círculo (PI \* radio<sup>2</sup>, deberás definir la constante PI), y muestra por pantalla el texto “El área del círculo es XX.XX”, donde XX.XX será el resultado de calcular el área.

###### Solución Implementada

02_area_circulo.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <h1>Página de prueba en PHP</h1>
        <?php
            $radio = 3.5;
            define('PI', 3.1416);
            $area = PI * $radio * $radio
        ?>
        <p>El área del circulo es <?php echo $area ?>.</p>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

Para definir constantes globales se utiliza `define('PI', 3.14159)` o la constante matemática interna `M_PI` de PHP. La función `round($val, 2)` o `number_format()` permite limitar los decimales impresos en pantalla.

## Evaluación de operadores de asignación, comparación y lógicos {#ej_01_3}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Copia el código de abajo y crea la página 03_echo.php e intenta predecir qué resultado va a sacar por pantalla cada instrucción cho de este código PHP. Luego podrás comprobar si estabas en lo cierto probándolo en un navegador.

###### Solución Implementada

03_echo.php

``` php
<?php
/**
 * Tema 01 - Ejercicio 3: Evaluación de expresiones lógicas y de asignación
 */
$num1 = 3;
$num2 = 5;
$num3 = 8;
$num1 *= 4; // $num1 pasa a ser 12

echo $num1; // Imprime: 12
echo "<br>";

echo $num1 <= $num2; // 12 <= 5 es falso -> echo de booleano false no muestra nada en pantalla (vacío)
echo "<br>";

echo $num3 > $num1 and $num3 > $num2; // 8 > 12 es falso -> echo false no muestra nada
echo "<br>";

echo $num3 > $num1 or $num3 > $num2; // 8 > 5 es verdadero (true) -> echo true muestra '1'
echo "<br>";

echo $num1 == $num2; // 12 == 5 es falso -> muestra vacío
echo "<br>";

echo $num1 != $num2; // 12 != 5 es verdadero -> muestra '1'
echo "<br>";
?>
```

###### Explicación Didáctica y Buenas Prácticas

En PHP, cuando se envía un valor booleano a `echo`, el valor `true` se convierte en la cadena `"1"`, mientras que `false` se convierte en una cadena vacía `""`. Si deseamos inspeccionar tipos y valores exactos en desarrollo se recomienda usar `var_dump()`.

## Estructura condicional simple if..else para comparar notas {#ej_01_4}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_4 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **04_prueba_if.php** en la carpeta de ejercicios del tema. Crea en ella dos variables llamadas `$nota1` y `$nota2`, y dales el valor de dos notas de examen cualesquiera (con decimales si quieres). Después, utiliza expresiones *if..else* para determinar qué nota es la mayor de las dos.

###### Solución Implementada

04_prueba_if.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <h1>Página de prueba en PHP</h1>
        <?php
            $nota1 = 7;
            $nota2 = 7.5;
            if ($nota1 > $nota2)
                echo "La nota mayor es: " .$nota1;
            else 
                echo "La nota mayor es: " .$nota2;
        ?>
        <p>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

La estructura de control `if..else` bifurca el flujo en función de la condición lógica evaluada. Si la condición es verdadera se ejecuta el primer bloque; en caso contrario, el bloque de reserva.

## Bifurcación múltiple if..elseif..else con tres valores {#ej_01_5}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_5 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Modifica el ejercicio anterior en uno nuevo llamado **05_prueba_if.php** añadiendo una tercera nota `$nota3`, y determinando cuál de las 3 notas es ahora la mayor. Para ello, deberás ayudarte esta vez de la estructura *if..elseif..else*.

###### Solución Implementada

05_prueba_if.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <h1>Página de prueba en PHP</h1>
        <?php
            $nota1 = 7;
            $nota2 = 7.5;
            $nota3 = 8;
            if ($nota1 > $nota2 && $nota1 > $nota3)
                echo "La nota mayor es: " .$nota1;
            elseif($nota2 > $nota1 && $nota2 > $nota3) 
                echo "La nota mayor es: " .$nota2;
            else 
            echo "La nota mayor es: " .$nota3;
        ?>
        <p>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

Con `elseif` podemos encadenar múltiples condiciones consecutivas. Alternativamente, la función nativa `max($nota1, $nota2, $nota3)` permite obtener el mayor directamente.

## Bucles for progresivo y regresivo con separadores condicionales {#ej_01_6}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_6 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **06_contador.php** en la carpeta de ejercicios del tema. Utiliza una estructura *for* para contar los números del 1 al 100 (separados por comas), y luego una estructura *while* para contar los números del 10 al 0 (una cuenta atrás, separada por guiones). Al final debe quedarte algo como esto:
>
> Terminal / Texto
>
> ``` php
> 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15...
> 10-9-8-7-6-5-4-3-2-1-0
> ```

###### Solución Implementada

06_contador.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <h1>Página de prueba en PHP</h1>
        <?php
            for ($i = 0; $i <= 100;$i++) {
                if ($i < 100) 
                    echo $i.",";
                else 
                    echo $i;
            }
            echo "<br>---------------------------<br>";
            $i = 10;
            while($i >= 1) {
                if ($i > 1) 
                    echo $i.",";
                else 
                    echo $i;
                $i--;
            }
        ?>
        <p>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

Demuestra el uso clásico de bucles `for ($i = 1; $i <= 100; $i++)` y bucles regresivos con decremento `$i--`. Se incluye una condición para evitar imprimir la coma final al término de la secuencia.

## Intercalación de bloques HTML y código de control PHP {#ej_01_7}

[Ver en Teoría](../../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/#ej_01_7 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Modifica el ejercicio anterior y crea una página llamada 07_contador_intercalar.php añade un encabezado *h1* y párrafos explicativos sobre lo que hace la página, intercalando código HTML y PHP  
> Por ejemplo, que te quede algo así:
>
> ### Contadores
>
> Este contador va del 1 al 100:
>
> 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15...
>
> Este otro va del 10 al 0:
>
> 10-9-8-7-6-5-4-3-2-1-0

###### Solución Implementada

07_contador_intercalar.php

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset ="UTF-8">
        <title>Ejercicio 1</title>
    </head>
    <body>
        <?php
        ?>
            <h1> Contadores </h1>
            <p> Este contador va del 1 al 100 </p>;
        <?php
            for ($i = 0; $i <= 100;$i++) {
                if ($i < 100) 
                    echo $i.",";
                else 
                    echo $i;
            }
        ?>
            echo "<p> Este otro va del 10 al 0</p>";
        <?php
            $i = 10;
            while($i >= 1) {
                if ($i > 1) 
                    echo $i.",";
                else 
                    echo $i;
                $i--;
            }
        ?>
        <p>
    </body>
</html>
```

###### Explicación Didáctica y Buenas Prácticas

PHP permite abrir y cerrar etiquetas dentro de un bucle o condicional, dejando el marcado HTML limpio en el cuerpo sin tener que concatenar gigantescas sentencias `echo`.

## Definición e invocación de funciones personalizadas {#ej_02_1}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **02_funciones** en tu carpeta de documentos de Apache, y dentro guarda los ejercicios de esta {{< g "sesion" "sesión" >}}. Crea una página llamada **01_saludo_funciones.php**. Crea en ella una función llamada `saludo($n)`, y pon dentro el código para que saque un saludo con el nombre que se le pase como parámetro. Por ejemplo, “Hola, Nacho”. Después, llama a esta función desde el código PHP para que muestre un saludo en la página con el nombre que quieras.

###### Solución Implementada

01_saludo_funciones.php

``` php
<?php
    function saludo($nombre)  {
        echo "<h1>hola  $nombre </h1>";
    }
    $nombre = "Javier Blasco";
    saludo($nombre);
?>
```

###### Explicación Didáctica y Buenas Prácticas

Encapsular lógica recurrente dentro de funciones `function saludo($nombre) { ... }` fomenta la reutilización del código y la legibilidad.

## Paso de argumentos para parametrizar un bucle contador {#ej_02_2}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **02_contador_funciones.php** en la carpeta de ejercicios de la {{< g "sesion" "sesión" >}}. Crea una función llamada `cuenta($a, $b)` que reciba dos parámetros y vaya contando de un número al otro, separando los números por comas. Después, pruébala en el código {{< g "php" "PHP" >}} haciendo que cuente del 10 al 20.

###### Solución Implementada

02_contador_funciones.php

``` php
<?php
    function cuenta($a,$b)  {
        echo ("<h1>vamos a contar desde $a hasta $b</h1>");
        for( $i=$a; $i<=$b; $i++)
            if ($i < $b)
                echo $i.",";
            else 
                echo $i;
    }
    cuenta(10,20);
?>
```

###### Explicación Didáctica y Buenas Prácticas

La función acepta el valor límite como parámetro formal, permitiendo invocar `cuenta(50)` o `cuenta(10)` dinámicamente según sea necesario.

## Paso de parámetros por referencia (&) para modificar variables {#ej_02_3}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **03_intercambia.php** en la carpeta de ejercicios. Añade dentro una función llamada `intercambia` que reciba 2 parámetros numéricos por referencia, y lo que haga sea intercambiar sus valores. Es decir, si recibe el parámetro `$a` y el `$b`, debe hacer que `$a` tome el valor de `$b`, y `$b` tome el valor de `$a`.

###### Solución Implementada

03_intercambia.php

``` php
<?php
/*
Crea una página llamada 03_intercambia.php en la carpeta de ejercicios. Añade dentro una función llamada intercambia que reciba 2 parámetros numéricos por referencia, y lo que haga sea intercambiar sus valores. Es decir, si recibe el parámetro $a y el $b, debe hacer que $a tome el valor de $b, y $b tome el valor de $a.
*/
    function intercambia(&$a,&$b)  {
        $aux = $a;
        $a = $b;
        $b = $aux;
    }
    $a = 10;
    $b = 20;
    echo ("<h1> Antes del intercambio  \$a = $a Y \$b= $b</h1>");
    intercambia($a,$b);
    echo ("<h1> Después del intercambio \$a = $a Y \$b= $b</h1>");
?>
```

###### Explicación Didáctica y Buenas Prácticas

Al anteponer el ampersand `&` en la declaración de parámetros (`function intercambia(&$a, &$b)`), la función recibe la dirección de memoria de las variables originales, permitiendo alterar su valor fuera del ámbito de la función.

## Parámetros con valores por defecto (argumentos opcionales) {#ej_02_4}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_4 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **04_descuento.php** en la carpeta de ejercicios. Crea una función llamada `calculaDescuento` que reciba un parámetro `$precio` con el precio de una compra, y un parámetro opcional llamado `$descuento` con el porcentaje de descuento a aplicar. Si no se pone este segundo parámetro, el valor por defecto será 0. La función devolverá con un *return* el precio con el descuento aplicado. Utiliza después la función desde el código PHP para calcular el descuento de un precio de 250 euros con un 10% de descuento, y el de un precio de 85 euros sin indicar descuento.

###### Solución Implementada

04_descuento.php

``` php
<?php
/*
Crea una página llamada 04_descuento.php en la carpeta de ejercicios. 
Crea una función llamada calculaDescuento que reciba un parámetro $precio con el precio de una compra,
y un parámetro opcional llamado $descuento con el porcentaje de descuento a aplicar. 
Si no se pone este segundo parámetro, el valor por defecto será 0. 
La función devolverá con un return el precio con el descuento aplicado. 
Utiliza después la función desde el código PHP para calcular el descuento de un precio de 250 euros 
con un 10% de descuento, y el de un precio de 85 euros sin indicar descuento.
*/
    function calculaDescuento($precio,$descuento=0)  {
        $precioDescuento = $precio - $precio * $descuento /100;
        echo ("Precio: $precio, descuento: $descuento, precio con el descuento: $precioDescuento");
    }
    $precio = 100;
    $descuento = 20;
    
    calculaDescuento($precio,$descuento)
?>
```

###### Explicación Didáctica y Buenas Prácticas

Los parámetros por defecto (`function calculaPrecio($precio, $descuento = 0.10)`) deben ubicarse siempre a la derecha de los obligatorios. Si el llamador no pasa el segundo argumento, PHP toma automáticamente el valor predeterminado.

## Modularización y reutilización con include y require {#ej_02_5}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_5 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> A partir del ejercicio anterior divide el código entre dos ficheros, uno llamado **05_funciones.php** donde pondremos todo el código menos la función y el otro **05_funciones.inc** donde pondremos la función. Añade el código necesario para que funcione

###### Solución Implementada

- 
- 

05_funciones_include.inc

``` php
<?php
    function calculaDescuento($precio,$descuento=0)  {
        $precioDescuento = $precio - $precio * $descuento /100;
        echo ("Precio: $precio, descuento: $descuento, precio con el descuento: $precioDescuento");
    }
    $precio = 100;
    $descuento = 20;
    
    calculaDescuento($precio,$descuento)
?>
```

05_funciones_include.php

``` php
<?php
/*
Crea una página llamada 04_descuento.php en la carpeta de ejercicios. 
Crea una función llamada calculaDescuento que reciba un parámetro $precio con el precio de una compra,
y un parámetro opcional llamado $descuento con el porcentaje de descuento a aplicar. 
Si no se pone este segundo parámetro, el valor por defecto será 0. 
La función devolverá con un return el precio con el descuento aplicado. 
Utiliza después la función desde el código PHP para calcular el descuento de un precio de 250 euros 
con un 10% de descuento, y el de un precio de 85 euros sin indicar descuento.
*/
    include "./05_funciones_include.inc";
   
    $precio = 100;
    $descuento = 20;
    
    calculaDescuento($precio,$descuento)
?>
```

###### Explicación Didáctica y Buenas Prácticas

Separar bibliotecas de funciones en archivos auxiliares (`.inc` o `.php`) y cargarlas mediante `require_once 'archivo.php'` previene la duplicación de código y errores de redefinición de funciones.

## Tratamiento de cadenas de texto (strlen, strtoupper, strpos) {#ej_02_6}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_6 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **06_manejo_textos.php**. Realiza en ella las siguientes operaciones:
>
> - Crea una variable `$radio` con un radio de circunferencia (el que quieras).
> - Crea una variable `$area` y calcula en ella el área del círculo, como has hecho en algún ejercicio anterior (PI \* radio<sup>2</sup>, definiendo la constante PI).
> - Crea una variable `$textoResultado` que diga “El área calculada del círculo es” y luego ponga la variable `$area`, mostrando sólo 2 decimales (utiliza la función `number_format`). Muestra luego esta variable por pantalla con un *echo*.
> - Crea una variable `$textoResultadoMayus` que convierta el texto anterior a mayúsculas, usando la función `strtoupper`. Muestra también esta variable por pantalla.
> - Crea una variable llamada `$textoResultadoModificado` que reemplace la palabra “calculada” por la palabra “obtenida”, usando la función `str_replace`, en la variable `$textoResultado`.
> - Averigua la longitud del texto de la variable anterior usando la función `strlen`.
> - Averigua en qué posición del texto de la variable anterior se encuentra la palabra “círculo”, usando la función `strpos`.
> - Crea una variable `$numeros` que tenga el valor “1,2,3,4,5”, y utiliza la función `explode` para quedarte con los números por separado. Sácalos por pantalla, separados por el signo “+” (“1+2+3+4+5”), y después, intenta sumarlos entre sí y mostrar el resultado de la suma a continuación (al final, te quedará algo como “1+2+3+4+5=15”).

###### Solución Implementada

06_manejo_textos.php

``` php
<?php
/*
    Crea una página llamada 06_manejo_textos.php. Realiza en ella las siguientes operaciones:

    Crea una variable $radio con un radio de circunferencia (el que quieras).
    Crea una variable $area y calcula en ella el área del círculo, como has hecho en algún ejercicio anterior (PI * radio2, definiendo la constante PI).
    Crea una variable $textoResultado que diga “El área calculada del círculo es” y luego ponga la variable $area, mostrando sólo 2 decimales (utiliza la función number_format). Muestra luego esta variable por pantalla con un echo.
    Crea una variable $textoResultadoMayus que convierta el texto anterior a mayúsculas, usando la función strtoupper. Muestra también esta variable por pantalla.
    Crea una variable llamada $textoResultadoModificado que reemplace la palabra “calculada” por la palabra “obtenida”, usando la función str_replace, en la variable $textoResultado.
    Averigua la longitud del texto de la variable anterior usando la función strlen.
    Averigua en qué posición del texto de la variable anterior se encuentra la palabra “círculo”, usando la función strpos.
    Crea una variable $numeros que tenga el valor “1,2,3,4,5”, y utiliza la función explode para quedarte con los números por separado. Sácalos por pantalla, separados por el signo “+” (“1+2+3+4+5”), y después, intenta sumarlos entre sí y mostrar el resultado de la suma a continuación (al final, te quedará algo como “1+2+3+4+5=15”).
*/
   
    define("PI",3.1416);
    $radio = 10;
    $area = PI * $radio + $radio;
    $textoResultado = "<p>El área calculada del circulo de radio $radio es ".number_format($area,2);
    echo "<p>".$textoResultado;

    $textoResultadoMayus = strtoupper($textoResultado);
    echo '<p>'.$textoResultadoMayus;

    $textoResultadoModificado = str_replace("calculada","obtenida",$textoResultado);
    echo ( "<p>".$textoResultadoModificado);

    echo "<p>la longitud de la variable anterior es: ".strlen($textoResultadoModificado);

    echo "<p>la palabra 'circulo' se encuentra en la posición ".strpos($textoResultadoModificado,'circulo');
    
    $textoNumeros = "1,2,3,4,5";
    $numeros = explode(',',$textoNumeros);
    $textoNumeros = implode('+',$numeros);
    $suma=0;
    foreach($numeros as $numero)
        $suma += $numero;
    echo "<p>la suma de $textoNumeros es: $suma";
?>
```

###### Explicación Didáctica y Buenas Prácticas

PHP ofrece funciones nativas potentes para manipulación de strings: `strlen()` para longitud, `strtoupper()` y `strtolower()` para mayúsculas/minúsculas, `strpos()` para búsqueda de subcadenas y `substr()` para extracción.

## Fechas y marcas de tiempo con date() y time() {#ej_02_7}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_7 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **07_ahora.php** en tu carpeta de ejercicios. Saca en la página la fecha y hora actuales en un formato como este: *07 Mar 2022 - 21:55:12*

###### Solución Implementada

07_ahora.php

``` php
<?php
/*
    Ejercicio 7:
Crea una página llamada 07_ahora.php en tu carpeta de ejercicios. 
Saca en la página la fecha y hora actuales en un formato como este: 07 Mar 2022 - 21:55:12
*/
   

$textoFecha = date("d M Y - H:i:s");
echo "la fecha actual es $textoFecha";
?>
```

###### Explicación Didáctica y Buenas Prácticas

La función `date('d/m/Y H:i:s')` formatea marcas de tiempo UNIX según los especificadores estándar de PHP. Configurar `date_default_timezone_set('Europe/Madrid')` asegura que la hora coincida con el huso horario local.

## Validación de formatos y rangos horarios {#ej_02_8}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_8 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **08_comprueba_hora.php** en tu carpeta de ejercicios. Crea una variable de texto con una hora en ella (por ejemplo, “21:30:12”), y luego procésala para extraer por separado la hora, el minuto y el segundo, y comprobar si es una hora válida. Por ejemplo, la hora anterior sí debería ser válida, pero si ponemos “12:63:11” no debería serlo, porque 63 no es un minuto válido.

###### Solución Implementada

08_comprueba_hora.php

``` php
<?php
/*
    Ejercicio 8:
    Crea una página llamada 08_comprueba_hora.php en tu carpeta de ejercicios. 
    crea una variable de texto con una hora en ella (por ejemplo, “21:30:12”), 
    y luego procésala para extraer por separado la hora, el minuto y el segundo, 
    y comprobar si es una hora válida. Por ejemplo, la hora anterior sí debería ser válida, 
    pero si ponemos “12:63:11” no debería serlo, porque 63 no es un minuto válido.
*/
   
$hora = "15:59:00";
if (preg_match("/^([0-1][0-9]|[2][0-3]):([0-5][0-9]):([0-5][0-9])$/", $hora, $partes) == 1)
{
    echo "<p>La hora completa es " . $partes[0];
    echo "<p>Hora " . $partes[1];
    echo "<p>Minutos " . $partes[2];
    echo "<p>Segundos" . $partes[3];  
} else {
    echo "Formato de hora no válido";
}
?>
```

###### Explicación Didáctica y Buenas Prácticas

Valida que los valores de hora, minuto y segundo se encuentren dentro de los rangos válidos (0..23 para horas, 0..59 para minutos/segundos) mediante operadores lógicos o expresiones regulares con `preg_match()`.

## Manejo de archivos del sistema: lectura y copias de seguridad {#ej_02_9}

[Ver en Teoría](../../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/#ej_02_9 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **09_copia_seguridad.php**. En la misma carpeta, crea un archivo llamado *datos.txt* con tus datos personales en varias líneas (Nombre, Dirección, Teléfono y E-mail, tuyos o inventados). Haz que la página php lea el archivo y lo guarde en otro llamado *copia_datos.txt*, en la misma carpeta.

###### Solución Implementada

- 
- 

09_CopiaSeguridad.php

``` php
<?php
    echo "<hr><h1>Manejo de ficheros 3</h1>";
    $fichero = "datos.txt";
    $fichero_copia = "copia_datos.txt";

    if (file_exists($fichero))
    {
        readfile($fichero);
        $contenido = file_get_contents($fichero);
        file_put_contents($fichero_copia, $contenido);
    }else 
        echo "El fichero ".$fichero." no existe";
        
?>
```

datos.txt

``` php
Javier Blasco
123456789A
Carretera de Los Olmos, 25
San Vicente del Raspeig
```

###### Explicación Didáctica y Buenas Prácticas

Operaciones básicas con el sistema de ficheros: `file_exists()` para verificar existencia, `copy()` para duplicar ficheros o `fopen()`, `fread()`, `fwrite()` y `fclose()` para lectura y escritura de bajo nivel.

## Generación dinámica de tablas de multiplicar con arrays {#ej_03_1}

[Ver en Teoría](../../ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php/#ej_03_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **03_arrays** donde colocar los ejercicios de esta sección. Define dentro una página llamada **01_tabla_multiplicar.php** en tu carpeta de ejercicios. Crea en ella un array numérico bidimensional donde en cada fila almacenes la tabla de multiplicar de un número del 0 al 9. Para rellenar el array de dos dimensiones debes utlizar un bucle anidado, no lo rellenes a mano. debería quedarte un array como éste (sin sacar nada por pantalla):

###### Solución Implementada

01_TablaMultiplicar.php

``` php
<?php
    //rellenado del array
    for($i=0; $i<=10; $i++){
        for($j=0;$j<=10;$j++) {
            $tabla[$i][$j] = $i*$j;
        }
    }

    //Mostrar la tabla de multiplicar de cada número

    for ($i =0; $i < count($tabla); $i++) {
        echo "<br>Tabla del $i:<br>";
        for ($j=0; $j < count($tabla[$i]); $j++)  {
            echo "<br> $i * $j = ".$tabla[$i][$j];
        }
        echo"<br>";
    }

?>
```

###### Explicación Didáctica y Buenas Prácticas

Uso de arrays indexados numéricamente para almacenar resultados y generación de una tabla HTML estructurada con `<table class="table">`.

## Matrices asociativas y bidimensionales de datos {#ej_03_2}

[Ver en Teoría](../../ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php/#ej_03_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página llamada **02_coches.php**. Define dentro un array bidimensional mixto donde:
>
> - La primera dimensión sea asociativa. Aquí pondremos matrículas de coches
> - La segunda dimensión será numérica. En cada casilla guardaremos la marca, modelo y número de puertas del coche en cuestión. Por ejemplo, el coche con matrícula “111BCD” puede ser un “Ford” (casilla 0), modelo “Focus” (casilla 1) de 5 puertas (casilla 2).
>
> Rellena el array con al menos 3 o 4 coches, y después utiliza las estructuras adecuadas para recorrerlo mostrando los datos de los coches ordenados por matrícula y posteriormente ordenador por marca y modelo.

###### Solución Implementada

02_Coches.php

``` php
<?php
    function mostrarCoches($coches){
        foreach ($coches as $matricula =>$coche) {
            echo"<br> $matricula $coche[0] - $coche[1] - $coche[2]";
        }
    }

    $coches = array(
        "12CBD" => array("FORD","FOCUS","5 PUERTAS"),
        "11CBD" => array("SEAT","IBIZA","3 PUERTAS"),
        "13CBD" => array("TOYOTA","LAND CRUISER","3 PUERTAS"),
        "16CBD" => array("TOYOTA","RAV 4","3 PUERTAS"),
        "18CBD" => array("TOYOTA","PRIUS","3 PUERTAS")
    );
 
    
    echo "<p>Mostrando los coches ordenados por MATRÍCULA</p>";
    ksort($coches);
    mostrarCoches($coches);

    echo "<p>Mostrando los coches ordenados por MARCA Y MODELO</p>";
    usort($coches,function($item1,$item2){
        if ($item1[0] == $item2[0])
            return $item1[1] <=> $item2[1];            
        else
            return $item1[0] <=> $item2[0];
    });
    mostrarCoches($coches);
   
?>
```

###### Explicación Didáctica y Buenas Prácticas

Estructuración de datos tabulares mediante arrays multidimensionales donde cada elemento es un array asociativo con claves semánticas (`'marca'`, `'modelo'`, `'precio'`), iterados mediante bucles `foreach`.

## Control de errores: operador @, die() y excepciones try..catch {#ej_03_3}

[Ver en Teoría](../../ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php/#ej_03_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Haz tres copias del *Ejercicio 9* del tema anterior y las llamas, **03_copia_seguridad_arroba.php**, **03_copia_seguridad_die.php** y **03_copia_seguridad_excepciones.php**. En todas ellas, cambia el nombre del fichero *datos.txt* por uno que no exista en la carpeta (por ejemplo, *aa.txt*), y controla el error que puede producirse en cada caso usando una arroba, la instrucción `die` o las excepciones, para ver cómo se controla en cada caso el error y qué hace la página.

###### Solución Implementada

- 
- 
- 

03_CopiaSeguridad_die.php

``` php
<?php
    echo "<hr><h1>Manejo de errores con die</h1>";
    $fichero = "aa.txt";
    $fichero_copia = "copia_datos.txt";

    file_exists($fichero) or die("No existe el fichero");
    readfile($fichero);
    $contenido = file_get_contents($fichero);
    file_put_contents($fichero_copia, $contenido);
  
?>
```

03_CopiaSeguridad_arroba.php

``` php
<?php
    echo "<hr><h1>Manejo de errores con @ </h1>";
    $fichero = "aa.txt";
    $fichero_copia = "copia_datos.txt";

    
    @readfile($fichero);
    @$contenido = file_get_contents($fichero);
    @file_put_contents($fichero_copia, $contenido);
?>
```

03_CopiaSeguridad_excepciones.php

``` php
<?php
    echo "<hr><h1>Manejo de errores con excepciones</h1>";
    $fichero = "aa.txt";
    $fichero_copia = "copia_datos.txt";

    try {
        $contenido = file("fich1.txt");        //$rr=4/0;
        if (!file_exists($fichero)) throw new Exception("el fichero $fichero no existe");
        readfile($fichero);
        $contenido = file_get_contents($fichero);
        file_put_contents($fichero_copia, $contenido);
       
       
    } 
    catch (Exception $ex) { echo "Se ha producido una excepcion ". $ex->getMessage();}
    catch (Error $e) { echo "Se ha producido un error ". $e->getMessage();}
    
?>
```

###### Explicación Didáctica y Buenas Prácticas

Comparativa de las tres aproximaciones de control de fallos en {{< g "php" "PHP" >}}: el operador de supresión `@` (desaconsejado en PHP moderno), corte inmediato con `or die()`, y el manejo profesional mediante bloques `try { ... } catch (Exception $e) { ... }`.

## Estructura compleja de Currículum con array multidimensional {#ej_03_4}

[Ver en Teoría](../../ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php/#ej_03_4 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una página en la carpeta de ejercicios llamada **04_curriculum.php** donde, utilizando variables variables, muestres parte de tu currículum (por ejemplo, un párrafo con tus estudios y otro con los idiomas que hablas), tanto en español como en otro idioma que elijas.

###### Solución Implementada

04_curriculum.php

``` php
<?php
    echo "<hr><h1>Variables variables</h1>";

    $estudios_es = "Ingeniero en Informática";
    $estudios_en = "Informatics Engineering";
    $idiomas_es = "Valenciano, Castellano y un poco de inglés";
    $idiomas_en = "Valencian, Spanish and a little  English";

    $idioma = "en";
    $estudios = "estudios_" . $idioma;
    $idiomas = "idiomas_" . $idioma;

    if ($idioma == "es")
        echo "<h1> Español </h1>"; 
    else
        echo "<h1> English </h1>";

    echo $$estudios."<br>";
    echo $$idiomas;
?>
```

###### Explicación Didáctica y Buenas Prácticas

Diseño de una ficha de presentación curricular renderizada a partir de un array con sub-arrays de formación, experiencia laboral y competencias técnicas, recorridos anidadamente mediante bucles `foreach ($datos as $clave => $seccion)`.

## Formulario de búsqueda de libros y recepción por método GET/POST {#ej_04_1}

[Ver en Teoría](../../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/#ej_04_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **04_formularios** donde colocar los ejercicios de esta {{< g "sesion" "sesión" >}}. Dentro, crea una subcarpeta llamada **01_libros** con dos páginas PHP:
>
> - **form_libros.php** con un {{< g "formulario" "formulario" >}} como el que se muestra a continuación. En la lista desplegable deben aparecer los géneros *Narrativa*, *Libros de texto* y *Guías y mapas*.
> - El formulario debe enviarse a una página llamada **result_libros.php** que muestre un resumen de lo que se ha enviado por el formulario, y tenga un enlace para volver al formulario anterior

###### Solución Implementada

- 
- 

form_libros.php

``` html
<form action="result_libros.php" method="POST">
    <label for="texto">Texto de búsqueda:</label>
    <input type="text" name="texto" id="texto" size="20" required><br>
    

    buscar en:<br>
    <input type="radio" id="titulo" name="buscar_en" value="titulo" required>
    <label for="titulo">titulo</label><br>
    <input type="radio" id="nombre" name="buscar_en" value="nombre" required>
    <label for="nombre">nombre</label><br>
    <input type="radio" id="autor" name="buscar_en" value="autor" required>
    <label for="autor">autor</label><br>

    <label for="tipo">Tipo de libro:</label>
    <select id="tipo" name="tipo">
      <option value="narrativa">Narrativa</option>
      <option value="libros_texto">Libros de texto</option>
      <option value="guias_mapas">Guias y mapas</option>
    </select>
    <p>
    <input type="submit" value="Enviar">
    </p>  
    <h2 style="color:red">Debes rellenar todos los campos</h2>

</form>
```

result_libros.php

``` php
<?php
    // recogida de datos
    $texto     = isset($_REQUEST['texto']) ? $_POST['texto'] : "undefined";
    $buscar_en = isset($_REQUEST['buscar_en']) ? $_POST['buscar_en']: "undefined";
    $tipo      = isset($_REQUEST['tipo']) ? $_POST['tipo'] : "undefined";

    // mostrado de datos
    echo "<h1> Recogida de datos del formulario</h1>";
    echo "<h2> Texto: $texto </h2>";
    echo "<h2> Buscar en: $buscar_en </h2>";
    echo "<h2> Tipo: $tipo </h2>";
?>
```

###### Explicación Didáctica y Buenas Prácticas

El formulario HTML envía los campos hacia la página de procesamiento mediante la variable superglobal `$_POST` o `$_GET`. Se debe utilizar `htmlspecialchars()` para neutralizar caracteres especiales e impedir vulnerabilidades XSS.

## Cálculo de presupuestos de departamentos con campos select {#ej_04_2}

[Ver en Teoría](../../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/#ej_04_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una subcarpeta llamada **02_departamentos** en tu carpeta de ejercicios. Dentro, crea estas dos páginas PHP:
>
> - **form_dep.php** con un formulario que mostrará una lista desplegable con 4 nombres de departamento: INFORMÁTICA, LENGUA, MATEMÁTICAS e INGLÉS.
> - Debajo crea una lista de seleccióm multiple con los mismos datos de antes y la llamas **departamentos\[\]**
> - El formulario se enviará a la página **presupuesto.php** que deberá recoger el departamento indicado por el usuario y le indicará el presupuesto asignado: INFORMÁTICA = 500 euros, LENGUA = 300 euros, MATEMÁTICAS = 300 euros, INGLÉS: 400 euros
> - En el caso de la seleccion múltiple mostrara la lista de departamentos y la suma del presupuesto asignado INFORMÁTICA, LENGUA, y MATEMÁTICAS = 1100 euros

###### Solución Implementada

- 
- 

form_dep.php

``` html
<form action="presupuesto.php" method="POST">
  <label for="departamento">Departamento:</label>
  <select id="departamento" name="departamento">
    <option value="INFORMÁTICA">INFORMÁTICA</option>
    <option value="LENGUA">LENGUA</option>
    <option value="MATEMÁTICAS">MATEMÁTICAS</option>
    <option value="INGLÉS">INGLÉS</option>
  </select>
  <hr>
  <label for="departamentos">Departamentos</label>
  <select multiple name="departamentos[]" size="5">
    <option value="INFORMÁTICA">INFORMÁTICA</option>
    <option value="LENGUA">LENGUA</option>
    <option value="MATEMÁTICAS">MATEMÁTICAS</option>
    <option value="INGLÉS">INGLÉS</option>
    </select>
    <hr>
  <input type="submit" value="Enviar" />
</form>
```

presupuesto.php

``` php
<?php
   function presupuesto($depto) {
        if ($depto == "INFORMÁTICA") return(500);
        if ($depto == "LENGUA")      return(300);
        if ($depto == "MATEMÁTICAS") return(300);
        if ($depto == "INGLÉS")      return(400);
        return(0);
    }

    $departamento = isset($_REQUEST['departamento']) ? $_REQUEST['departamento'] : "";
    $departamentos = isset($_REQUEST['departamentos']) ? $_REQUEST['departamentos'] :Array();
    $total = 0;
    $dep = "";
    $cantidad = count($departamentos);
    if ($cantidad > 0 ){
        for ($i = 0; $i < $cantidad; $i++) {
            if ($i == $cantidad - 1 && $cantidad > 1 )   $dep .= " Y ";
            if ($i < $cantidad - 1 && $cantidad > 1 && $i > 0)    $dep .=  ", ";
            $dep .= $departamentos[$i];
            $total += presupuesto($departamentos[$i]);       
        }
    }
    
    
    echo "<h2> el presupuesto de $departamento  es ".presupuesto($departamento)." euros</h2>";
    echo "<h2> el presupuesto de $dep es $total euros</h2>";
```

###### Explicación Didáctica y Buenas Prácticas

Procesamiento de menús desplegables `<select>` e inputs numéricos. El script de destino valida que los valores recibidos existan y realiza cálculos aritméticos condicionales antes de presentar el presupuesto final.

## Formulario de departamentos con casillas checkbox múltiples {#ej_04_3}

[Ver en Teoría](../../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/#ej_04_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Copia el ejercicio anterior a una carpeta llamada **03_form_depto** Modifica el ejercicio anterior, creando una página más llamada **form_dep2.php** que, en lugar de un formulario con la lista desplegable, muestre al usuario 4 enlaces con los 4 nombres de departamento. Los enlaces deben enviar (todos) a la página presupuesto.php, indicando cuál es el departamento seleccionado, para que obtengamos el mismo resultado que con el formulario anterior.

###### Solución Implementada

- 
- 

form_dept2.php

``` html
<p><a href="presupuesto.php?departamento=INFORMÁTICA"> INFORMÁTICA </a>
<p><a href="presupuesto.php?departamento=LENGUA"> LENGUA </a>
<p><a href="presupuesto.php?departamento=MATEMÁTICAS"> MATEMATICAS </a>
<p><a href="presupuesto.php?departamento=INGLÉS"> INGLÉS </a>
```

presupuesto.php

``` php
<?php
   function presupuesto($depto) {
        if ($depto == "INFORMÁTICA") return(500);
        if ($depto == "LENGUA")      return(300);
        if ($depto == "MATEMÁTICAS") return(300);
        if ($depto == "INGLÉS")      return(400);
        return(0);
    }

    $departamento = isset($_REQUEST['departamento']) ? $_REQUEST['departamento'] : "";

    echo "<h2> el presupuesto de $departamento  es ".presupuesto($departamento)." euros</h2>";
```

###### Explicación Didáctica y Buenas Prácticas

Al nombrar los checkboxes con corchetes en HTML (`name="servicios[]"`), PHP recopila automáticamente todas las casillas marcadas por el usuario en forma de array en `$_POST['servicios']`.

## Formulario autónomo unificado (auto-procesamiento en la misma página) {#ej_04_4}

[Ver en Teoría](../../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/#ej_04_4 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta y la llamas **04_presupuesto**, crea dentro una página llamada **04_presupuesto.php** que tenga el formulario con la lista desplegable de departamentos, y se llame a sí misma para calcular el presupuesto según lo que se envíe por su propio formulario.

###### Solución Implementada

04presupuesto2.php

``` html
<form action= <?PHP echo $_SERVER['PHP_SELF']; ?> method="POST">
        <label for="departamento">Departamento:</label>
        <select id="departamento" name="departamento">
            <option value="INFORMÁTICA">INFORMÁTICA</option>
            <option value="LENGUA">LENGUA</option>
            <option value="MATEMÁTICAS">MATEMÁTICAS</option>
        <option value="INGLÉS">INGLÉS</option>
        </select>  
        <input type="submit" value="Enviar" /> 
    </form>
<?php
    if (isset($_REQUEST['departamento'])) {
        $departamento = isset($_REQUEST['departamento']) ? $_REQUEST['departamento'] : "";
        $departamentos = isset($_REQUEST['departamentos']) ? $_REQUEST['departamentos'] : "";
        switch ($departamento){
            case "INFORMÁTICA":
                $presupuesto = 500;
                break;
            case "LENGUA":
                $presupuesto = 300;
                break;
            case "MATEMÁTICAS":
                $presupuesto = 300;
                break;
            case "INGLÉS":
                $presupuesto = 400;
                break;
            default:
                echo "departamento incorrecto: $departamento";
                break;
        }
        echo "<h2> el presupuesto de $departamento es $presupuesto euros</h2>";
       
    }
?>
```

###### Explicación Didáctica y Buenas Prácticas

Patrón clásico de auto-procesamiento donde la página detecta si ha recibido un envío mediante `if ($_SERVER['REQUEST_METHOD'] === 'POST')` o `isset($_POST['enviar'])`. Si no se ha enviado, muestra el formulario vacío; si ya se envió, valida los datos y muestra los errores o resultados en la misma vista.

## Subida de archivos y ficheros multimedia con \$\_FILES {#ej_04_5}

[Ver en Teoría](../../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/#ej_04_5 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea en tu carpeta de ejercicios una subcarpeta llamada **05_ficheros**. Dentro, crea un formulario llamado **form_imagen.php** que permita seleccionar un archivo y subirlo a una página llamada **subir_imagen.php**. Además del campo para la imagen, añadiremos un campo de texto para indicar el título de la imagen. En la página *subir_imagen.php* comprobaremos que el fichero subido es una imagen, y si lo es, lo copiaremos a una subcarpeta *imgs* y mostraremos la imagen subida en la misma página *subir_imagen.php*, junto con su título.

###### Solución Implementada

- 
- 

form_imagen.php

``` html
<form action="subir_imagen.php" method="post" enctype="multipart/form-data">
        <p><label>titulo de la imanen<input type="text" name ="texto"></label>
        <p><input type="file" name="fichero" />        
        <p><input type="hidden" name="MAX_FILE_SIZE" value="20000" />
        <p><input type="submit" value="Enviar" /> 
    </form>
```

subir_imagen.php

``` php
<?php
    if (isset($_REQUEST['texto'])){
        echo "se envia algo";
        if (is_uploaded_file ($_FILES['fichero']['tmp_name']) &&
         ( $_FILES['fichero']['type'] == "image/jpeg" || $_FILES['fichero']['type'] == "image/png"))
        {
            echo ("<pre>");
            print_r($_FILES);
            echo("</pre>");
            $directorio = "./imgs/";
            if (!file_exists($directorio))  mkdir($directorio);

            $fichero =  $_FILES['fichero']['name']; 
            move_uploaded_file ($_FILES['fichero']['tmp_name'], $directorio.$fichero); 

            print ("<p>Fichero subido correctamente</p>");
            print("<p>Nombre: ".$_FILES['fichero']['name'] );
            print("<p>Destino: ".$directorio . $fichero );
            print("<p><img src=".$directorio. $fichero .">");
        } else
        print ("No se ha podido subir el fichero\n");
    }
?>
```

###### Explicación Didáctica y Buenas Prácticas

El formulario requiere obligatoriamente el atributo `enctype="multipart/form-data"`. El servidor recibe los metadatos en `$_FILES['foto']` y tras validar el tamaño, tipo MIME y posibles errores, traslada el archivo temporal a su destino definitivo con `move_uploaded_file()`.

## Redirección HTTP con cabecera header('Location: ...') {#ej_05_1}

[Ver en Teoría](../../ud06-php/teoria/06-redirecciones-http-e-inclusiones-modulares/#ej_05_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **05_redirecciones** donde ubicar los ejercicios de esta {{< g "sesion" "sesión" >}}. Copia en ella la carpeta *01_libros* de la sesión anterior, y modifica la página *result_libros.php* para que, si el texto a buscar que le llega del {{< g "formulario" "formulario" >}} está vacío, o no le han llegado datos del formulario (por ejemplo, porque hemos cargado esta página directamente, sin pasar por el formulario), redirija a la página *form_libros.php* para rellenar los datos.
>
> Trata de mostrar un mensaje de error en color rojo, en el formulario, indicando que “Debes rellenar todos los campos antes de enviar el formulario”.
>
> En el caso de que algún campo se envie vacio muestra en **result_libros.php** un mensaje de color rojo donde digas que hay datos sin rrellenar y a los 3 segundos redireccionas al formulario

###### Solución Implementada

- 
- 

form_libros.php

``` html
<form action="result_libros.php" method="POST">
    <label for="texto">Texto de búsqueda:</label>
    <input type="text" name="texto" id="texto" size="20"><br>
    

    buscar en:<br>
    <input type="radio" id="titulo" name="buscar_en" value="titulo">
    <label for="titulo">titulo</label><br>
    <input type="radio" id="nombre" name="buscar_en" value="nombre">
    <label for="nombre">nombre</label><br>
    <input type="radio" id="autor" name="buscar_en" value="autor">
    <label for="autor">autor</label><br>

    <label for="tipo">Tipo de libro:</label>
    <select id="tipo" name="tipo">
    <option value="">Selecciona uno</option>
      <option value="narrativa">Narrativa</option>
      <option value="libros_texto">Libros de texto</option>
      <option value="guias_mapas">Guias y mapas</option>
    </select>

    <input type="submit" value="Enviar" />
    <h2 style="color:red">Debes rellenar todos los campos</h2>

</form>
```

result_libros.php

``` php
<?php
    // recogida de datos
    $texto     = isset($_REQUEST['texto']) ? $_REQUEST['texto'] : "";
    $buscar_en = isset($_REQUEST['buscar_en']) ? $_REQUEST['buscar_en']: "";
    $tipo      = isset($_REQUEST['tipo']) ? $_REQUEST['tipo'] : "";

    if (empty($texto) || empty($buscar_en) || empty($tipo)) {
        header("Refresh:3;url=form_libros.php");
        echo '<h2 style="color:red">Debes rellenar todos los campos</h2>';
    }
    else {
        // mostrado de datos
        echo "<h1> Recogida de datos del formulario</h1>";
        echo "<h2> Texto: $texto </h2>";
        echo "<h2> Buscar en: $buscar_en </h2>";
        echo "<h2> Tipo: $tipo </h2>";
    }
?>
```

###### Explicación Didáctica y Buenas Prácticas

Si un formulario recibe campos vacíos o peticiones no autorizadas, se envía una cabecera de redirección `header('Location: form_libros.php?error=1')` seguida inmediatamente de `exit;` para impedir que se continúe procesando el script.

## Plantillas modulares con cabeceras y fragmentos reutilizables {#ej_05_2}

[Ver en Teoría](../../ud06-php/teoria/06-redirecciones-http-e-inclusiones-modulares/#ej_05_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Copia la carpeta del ejercicio de libros anterior con el nombre 02_libros. Añade en la carpeta un nuevo archivo llamado *cabecera.inc*, con la cabecera de las dos páginas web (el *html*, *head*, algún estilo {{< g "css" "CSS" >}} como color de fondo o tipo de letra, y algún logo en el body que encuentres por Internet relacionado con el mundo de los libros). Después, haz que las otras dos páginas (*form_libros.php* y *result_libros.php*) incluyan la nueva cabecera y quiten las suyas propias, para compartir cabecera.

###### Solución Implementada

- 
- 
- 

cabecera.inc

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background-color:grey;
            }
        </style>
    </head>
    <body>
        <h1> Incluir páginas dentro de otras </h1>
        <hr>
```

form_libros.php

``` php
<?php include('cabecera.inc'); ?>
<form action="result_libros.php" method="POST">
    <label for="texto">Texto de búsqueda:</label>
    <input type="text" name="texto" id="texto" size="20"><br>
    

    buscar en:<br>
    <input type="radio" id="titulo" name="buscar_en" value="titulo">
    <label for="titulo">titulo</label><br>
    <input type="radio" id="nombre" name="buscar_en" value="nombre">
    <label for="nombre">nombre</label><br>
    <input type="radio" id="autor" name="buscar_en" value="autor">
    <label for="autor">autor</label><br>

    <label for="tipo">Tipo de libro:</label>
    <select id="tipo" name="tipo">
      <option value="">Elegir una</option>
      <option value="narrativa">Narrativa</option>
      <option value="libros_texto">Libros de texto</option>
      <option value="guias_mapas">Guias y mapas</option>
    </select>

    <input type="submit" value="Enviar" />
    <h2 style="color:red">Debes rellenar todos los campos</h2>
</form>
```

result_libros.php

``` php
<?php include('cabecera.inc'); ?>
<?php
    // recogida de datos
    $texto     = isset($_REQUEST['texto']) ? $_POST['texto'] : "";
    $buscar_en = isset($_REQUEST['buscar_en']) ? $_POST['buscar_en']: "";
    $tipo      = isset($_REQUEST['tipo']) ? $_POST['tipo'] : "";

    if (empty($texto) || empty($buscar_en) || empty($tipo)) {
        header("Refresh:3;url=form_libros.php");
        echo '<h2 style="color:red">Debes rellenar todos los campos</h2>';
    }
    else {
        // mostrado de datos
        echo "<h1> Recogida de datos del formulario</h1>";
        echo "<h2> Texto: $texto </h2>";
        echo "<h2> Buscar en: $buscar_en </h2>";
        echo "<h2> Tipo: $tipo </h2>";
    }
?>
```

###### Explicación Didáctica y Buenas Prácticas

Estructurar la aplicación web separando la barra de navegación, la cabecera HTML y los estilos en archivos comunes incluidos con `include 'cabecera.inc'` garantiza un diseño uniforme en todas las pantallas.

## Flujo completo de validación, subida de imágenes y manejo de errores {#ej_05_3}

[Ver en Teoría](../../ud06-php/teoria/06-redirecciones-http-e-inclusiones-modulares/#ej_05_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una subcarpeta llamada **03_formulario**. Dentro, crea un formulario llamado **formulario.php** que permita introducir un nombre, un email y subir un fichero con una imagen a la misma página *formulario.php*.
>
> El fichero de imagen debes guardarlo en una subcarpeta llamada *fotos*, que debes crear previamente. Además, debes comprobar si se ha enviado el formulario o no.
>
> Debes comprobar que se envían todos los campos del formulario; si algún campo está vacío debes redirigir a una página *error.php*, donde mostrarás un mensaje personalizado según el campo que esté vacío. Por ejemplo, si el campo *nombre* está vacío debes mostrar el mensaje “Debes indicar tu nombre”. El mensaje personalizado lo puedes enviar mediante un enlace: *error.php?mensaje=Debes indicar tu nombre*. Además, la página de *error.php* mostrará un enlace que permitirá volver a la página formulario.php
>
> Si se han rellenado todos los campos, debes mostrar el valor de los campos enviados e insertar la imagen en la página.

###### Solución Implementada

- 
- 
- 
- 

cabecera.inc

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        <!-- cabecera para vaciar la cache -->
        <meta http-equiv='expires' content='0'>
        <meta http-equiv='pragma' content='no-cache'>
        <meta http-equiv="Last-Modified" content="0">
        <meta http-equiv="Cache-Control" content="no-cache, mustrevalidate">

        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background-color:grey;
            }
        </style>
    </head>
    <body>
        <h1> Lenguaje de marcas - Iniciación a PHP - <?php echo $_SERVER['PHP_SELF']; ?> </h1>
        <hr>
```

formulario.php

``` php
<?php  
  include('cabecera.inc');

  if (isset($_REQUEST['login']) && isset($_REQUEST['password']) && isset($_FILES['fichero']['tmp_name'])) {
    $login = isset($_REQUEST['login']) ? $_REQUEST['login'] : "";
    $password = isset($_REQUEST['password']) ? $_REQUEST['password'] : "";
    $fichero = isset($_FILES['fichero']) ? $_FILES['fichero']['tmp_name'] : "";

    if (is_uploaded_file ($_FILES['fichero']['tmp_name']))   {
      $nombreDirectorio = "fotos/";
      $idUnico = time();   
      $nombreFichero = $idUnico . "-" . $_FILES['fichero']['name']; 
      move_uploaded_file ($_FILES['fichero']['tmp_name'], $nombreDirectorio .  $nombreFichero); 
    } else
        print ("No se ha podido subir el fichero\n");

    if (empty($login) || empty($password) || empty($fichero)) {
      $error = empty($login) ? "falta el usuario "  : "";
      $error .=  empty($password) ? "falta la  contraseña " : "";
      $error .=  empty($fichero) ? "falta la foto " : "";
      header("Location:error.php?error=".$error);
    }else {
      echo "<h2> tu login : $login </h2>";
      echo "<h2> tu password : $password </h2>";
      echo "<h2> tu foto : $fichero </h2>";
    }
  }else {
    ?>
    <form action="<?php echo $_SERVER['PHP_SELF']; ?>" method="POST" enctype="multipart/form-data">
        <label for="login">Usuario:</label>
        <input type="text" name="login" id="login" size="20" ><br>
        

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" >

        <p><label for="foto">Fotografia</label>
        <input type="file" id="fichero"  name="fichero" >

        <input type="hidden" name="MAX_FILE_SIZE" value="20000" />
        <p><input type="submit" id="enviar"  value="Enviar" >
      </form>
    <?php
  }
  include('pie.inc');
  ?>
```

error.php

``` php
<?php 
include('cabecera.inc'); 

$error = $_GET['error'];
// mostrado de datos
echo "<h1>  ERROR </h1>";
echo "<h2>  $error </h2>";
echo "<a href='formulario.php'> Volver al formulario </a>";
        
include('pie.inc'); 
?>
```

pie.inc

``` html
<hr>
        <footer>Lenguaje de marcas - Iniciación a PHP</footer>
    </body>
  </html>
```

###### Explicación Didáctica y Buenas Prácticas

Arquitectura modular completa de un formulario con verificación de campos de texto, renombrado aleatorio o temporal de imágenes con `time()` para evitar colisiones y redirección a una vista de error descriptiva ante cualquier fallo.

## Gestión de preferencias del usuario mediante Cookies del navegador {#ej_06_1}

[Ver en Teoría](../../ud06-php/teoria/07-persistencia-de-estado-cookies-y-sesiones-en-php/#ej_06_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta **06_cookies_sesiones** para los ejercicios de esta sesión, y dentro una subcarpeta **01_preferencias** con las siguientes páginas {{< g "php" "PHP" >}}:
>
> - **preferencias.php** con un formulario que le pida al usuario su nombre y su color favorito (a elegir de una lista desplegable, o con el control input type=”color” de {{< g "html5" "HTML5" >}}). El formulario deberá enviarse a *guarda_prefs.php*.
> - **guarda_prefs.php** que recogerá los datos del formulario anterior, y los guardará en dos cookies llamadas *nombreusu* y *colorusu*, con 5 minutos de duración. Esta página redirigirá (con *header*) a la página *index.php* una vez almacenadas las cookies.
> - **index.php** que, si hay cookies guardadas del usuario, mostrará una página con el color de fondo preferido y un mensaje personalizado de bienvenida (por ejemplo, “Bienvenido, Nacho”). Si no hay cookies guardadas, mostrará una página con fondo blanco y el mensaje “Página de inicio”. En cualquiera de los dos casos, habrá un enlace para ir al formulario preferencias.php.
> - añade una página **borrar_prefs.php** que elimine las preferencias (cookies) del usuario actual, y redirija a *index.php*. Pon un enlace “Borrar preferencias” en el *index.php* que llame a esta página, pero que se muestre sólo cuando el usuario actual tenga preferencias guardadas.

###### Solución Implementada

- 
- 
- 
- 

index.php

``` php
<?php
if (isset($_COOKIE['nombreusu']) && isset($_COOKIE['colorusu'])) {
    $color = $_COOKIE['colorusu'];
    $nombre = $_COOKIE['nombreusu'];
    echo "<style>body { background-color: " . $color . "; }</style>";
    echo "<h1>bienvenido ".$nombre."</h1>";
}else{
    echo "<style>body { background-color:white; }</style>";
    echo "<h1>Página de inicio</h1>";
}
echo "<p><a href='preferencias.php'>Preferencias</a>";
echo "<p><a href='borrar_prefs.php'>Borrar Preferencias</a>"
?>
```

preferencias.php

``` html
<form action="guarda_prefs.php" method="POST">
    <p>nombre: <input type="text" name = "nombre" required>
    <p>color: <input type="color" name = "color" required>
    <p><input type="submit" value="Enviar">
</form>
```

guarda_prefs.php

``` php
<?php
echo $_POST["nombre"];
echo $_POST["color"];
setcookie("nombreusu",$_POST["nombre"], time()+300);
setcookie("colorusu",$_POST["color"], time()+300);
header('Location:index.php');
?>
```

borrar_prefs.php

``` php
<?php
    setcookie("nombreusu","",-1);
    setcookie("colorusu","", -1);
    header('Location:index.php');
?>
```

###### Explicación Didáctica y Buenas Prácticas

Uso de `setcookie('nombre', $valor, time() + 3600*24*30)` para persistir preferencias (idioma, tema de color) en el cliente. Para eliminar una cookie se invoca `setcookie()` con una fecha de caducidad en el pasado (`time() - 3600`).

## Implementación de un Carrito de la Compra en Sesión con \$\_SESSION {#ej_06_2}

[Ver en Teoría](../../ud06-php/teoria/07-persistencia-de-estado-cookies-y-sesiones-en-php/#ej_06_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **02_carro** con una página llamada **carro.php** con una lista de enlaces de diferentes artículos y su precio. Por ejemplo:
>
> - Zapatillas Nike (60 euros)
> - Sudadera Domyos (15 euros)
> - Pala de pádel Vairo (50 euros)
> - Pelota de baloncesto Molten (20 euros)
>
> Puedes alimentar la lista desde un array de artículos previamente definido en PHP, como este:
>
> PHP
>
> ``` php
> $articulos = array(
>     array("id" => 1, "nombre" => "Zapatillas Nike", "precio" => 60),
>     array("id" => 2, "nombre" => "Sudadera Domyos", "precio" => 15),
>     array("id" => 3, "nombre" => "Pala de pádel Vairo", "precio" => 50),
>     array("id" => 4, "nombre" => "Pelota de baloncesto Molten", "precio" => 20)
> );
> ```
>
> Cada vez que el usuario haga clic en un artículo, se enviará a la propia página, recogerá el código o *id* del artículo (que se le enviará como parámetro) y con ello buscará el artículo en el catálogo y acumulará en sesión el total de lo que ha ido comprando, junto con un listado de los artículos que ha seleccionado, para mostrarlo todo por pantalla. Por ejemplo:
>
> Terminal / Texto
>
> ``` php
> - Zapatillas Nike (60 euros)
> - Pala de pádel Vairo (50 euros)
> Total comprado: 110 euros
> ```
>
> Añade un enlace a la página que sea “Vaciar carro” que limpie el carro y deje así el total a 0.

###### Solución Implementada

carro.php

``` php
<?php
session_start();
//si han pulsado en vaciar el carrito o el carrito no existe inicializo el carrito y el total
if (isset($_REQUEST['borrar']) || !isset($_SESSION['carrito'])){
    $_SESSION['carrito'] = array();
    $_SESSION['total'] = 0;
    //session_destroy();
}
// los articulos
$articulos = array(
    array("id" => 1, "nombre" => "Zapatillas Nike", "precio" => 60),
    array("id" => 2, "nombre" => "Sudadera Domyos", "precio" => 15),
    array("id" => 3, "nombre" => "Pala de pádel Vairo", "precio" => 50),
    array("id" => 4, "nombre" => "Pelota de baloncesto Molten", "precio" => 20)
);
//muestro los articulos
foreach ($articulos as $articulo)  {
    $id     = $articulo['id'];
    $nombre = $articulo['nombre'];
    $precio = $articulo['precio'];
    echo "<p>$id - <a href=carro.php?id=$id> $nombre </a> - $precio ";
}

//si han pulsado en un articulo, lo añado al carrito como un array y sumo el precio
if (isset($_REQUEST['id'])){
    foreach($articulos as $articulo) {
        if ($articulo["id"] == $_REQUEST["id"]) {
            array_push($_SESSION["carrito"], $articulo);
            $_SESSION["total"] += $articulo["precio"];
        }
    }
}
//muestro el carrito-------------------
if (isset($_SESSION['carrito'])) {
    echo "<h2> Carrito </h2>";
    foreach ($_SESSION["carrito"] as $articulo){
        echo "<p>".$articulo["nombre"] ." (" .$articulo["precio"] . ") euros";
    }
    echo "<p>TOTAL: " . $_SESSION["total"] . "<p>";
    echo "<p><a href=carro.php?borrar=si>Borrar carro</p>";
}  

?>
```

###### Explicación Didáctica y Buenas Prácticas

Toda página que interactúe con sesiones debe iniciar con `session_start()` antes de producir ninguna salida HTML. El array asociativo `$_SESSION['carrito']` conserva los artículos añadidos a lo largo de la navegación del usuario.

## Sistema de Autenticación de Usuarios y Control de Acceso {#ej_06_3}

[Ver en Teoría](../../ud06-php/teoria/07-persistencia-de-estado-cookies-y-sesiones-en-php/#ej_06_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta **03_login** en la carpeta de ejercicios. Dentro vamos a crear un pequeño sistema de login y uso de {{< g "sesion" "sesiones" >}}. Crea los siguientes archivos:
>
> - **usuarios.txt** donde vamos a guardar varios logins y passwords de prueba, separados por “:”, uno por fila, como en este ejemplo:
>
> Terminal / Texto
>
> ``` php
> usu1:pass1
> usu2:pass2
> prueba:passprueba
> ```
>
> - **cabecera.inc** que hará lo siguiente:
>   - Comprobará si existe en sesión un atributo llamado *loginusu*. Si no existe, redirigirá a la página *login.php* que haremos después. Si existe, sacará un menú de enlaces a las páginas *pag1.php* y *pag2.php* y a *cerrar_sesión* este enlace llama a la propia página cerrando la sesión
>   - Crea las páginas **index.php**, **pag1.php** y **pag2.php** que incluyan la cabecera anterior (con *require*), y como contenido, ponles simplemente un mensaje de bienvenida diferente para cada página (para identificarlas).
>   - Finalmente, la página de **login.php** tendrá un {{< g "formulario" "formulario" >}} para pedirle al usuario su login y password, y se llamará a sí misma. Los datos que reciba del formulario, los comparará con los del fichero *usuarios.txt* para ver si coincide con alguno. Si coincide, creará un atributo *loginusu* en sesión con el login del usuario y redirigirá a *index.php*. Si no coincide con ninguno, se volverá a cargar el propio formulario, con un mensaje de error en rojo indicando que el login o la contraseña son incorrectos.

###### Solución Implementada

- 
- 
- 
- 
- 

cabecera.inc

``` php
<?php
session_start();

echo "<a href=?borrar=si>Cerrar sesión</a>";

if (isset($_REQUEST["borrar"])){
    session_destroy();
    header("Location:login.php");
}

if (!isset( $_SESSION['loginusu'])){
   header("Location:login.php");

}else {
    echo "<p><a href=pag1.php>pag1.php</a>";
    echo "<p><a href=pag2.php>pag2.php</a>";
} 
?>
```

login.php

``` php
<?php
session_start();
if (isset($_REQUEST['usuario']) && isset($_REQUEST['contrasenya'])) {
    $fichero = file('usuarios.txt');

    foreach ($fichero as $fila){
        $elemento = explode(':', $fila);
        $usuario = trim($elemento[0]);
        $contrasenya = trim($elemento[1]);
        if ($_REQUEST['usuario']==$usuario && $_REQUEST['contrasenya']==$contrasenya){
            $_SESSION['loginusu'] = $_REQUEST['usuario'];
            echo $_SESSION['loginusu'];
            header("Location:index.php");
        }
    }
    echo "<p style='color:red'>usuario o contraseña incorrectos</p>";
}
?>
<form action="<?php echo $_SERVER['PHP_SELF'] ?>" method="POST">
    <p>usuario:<input type="text" name="usuario" required>
    <p>contraseña:<input type="password" name="contrasenya" required>
    <p><input type="submit" value="Enviar">
</form>
```

index.php

``` php
<?php
require('cabecera.inc');
echo "<h1>index.php</h1>"; 
?>
```

pag1.php

``` php
<?php
require('cabecera.inc');
echo "<h1>pag1.php</h1>";
?>
```

pag2.php

``` php
<?php
require('cabecera.inc');
echo "<h1>pag2.php</h1>"; 
?>
```

###### Explicación Didáctica y Buenas Prácticas

El usuario envía sus credenciales; tras comprobar la coincidencia, se almacena su identidad en `$_SESSION['usuario'] = $usuario`. Las páginas protegidas verifican `if (!isset($_SESSION['usuario'])) { header('Location: login.php'); exit; }`. El cierre de sesión se ejecuta con `session_destroy()`.

## Peticiones asíncronas con AJAX y XMLHttpRequest en texto plano {#ej_07_1}

[Ver en Teoría](../../ud06-php/teoria/08-comunicacion-asincrona-frontend-backend-ajax-y-jso/#ej_07_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta 07_ajax para los ejercicios de esta sesión:
>
> Dentro de esta carpeta, define una carpeta llamada **01_listacompra** con una página llamada **lista_compra.html** que tenga algún encabezado *h1* que diga “Lista de la compra”, y un espacio para cargar una lista no ordenada de elementos. Cuando pulsemos un botón “Cargar lista” llamaremos por {{< g "ajax" "AJAX" >}} a una página **listado.php**, . de la misma carpeta, que devolverá una lista de la compra leída de un fichero de texto, y transformada a lista no ordenada en HTML. Al recibirla, se mostrará la lista en el lugar habilitado de la página HTML.

###### Solución Implementada

- 
- 
- 

listacompra.html

``` html
<!DOCTYPE html>
<html>
    <head>
        <meta charset="UTF-8">
        <script >
            window.onload = function() {
                function verLista() {
                    const xhttp = new XMLHttpRequest();
                    xhttp.onreadystatechange = function() {
                        if (this.readyState == 4 && this.status == 200) {                
                            let contenido = document.getElementById("contenido");
                            contenido.innerHTML = this.responseText;
                        }
                    }
                    xhttp.open("GET", "listado.php", true);
                    xhttp.send();
                }
                document.getElementById("enviar").addEventListener("click",verLista);
            }
        </script>
    </head>
    <body>
        <input type="button" id="enviar"  value="Enviar">
        <div id ="contenido">
        </div>
    </body>
</html>
```

listado.php

``` php
<?php
    $html ="<p>Lista obtenida desde el fichero 'listado.txt'";
    $html .= "<ul>";
    $fichero = file('listado.txt');
    echo "<pre>";
    print_r($fichero);
    echo "</pre>";
    foreach ($fichero as $fila){
        $html .= "<li> $fila</li>";
    }
    $html .= "</ul>";
    echo $html;
?>
```

listado.txt

``` php
1 - Pan
2 - Carne
2 - Pipas
3 - Leche
4 - Agua
5 - Monster
```

###### Explicación Didáctica y Buenas Prácticas

El navegador utiliza el objeto {{< g "javascript" "JavaScript" >}} `XMLHttpRequest` (o la moderna API `fetch()`) para solicitar un recurso backend sin recargar la página y actualiza dinámicamente el {{< g "dom" "DOM" >}} con la respuesta recibida.

## Intercambio de datos asíncronos en formato JSON {#ej_07_2}

[Ver en Teoría](../../ud06-php/teoria/08-comunicacion-asincrona-frontend-backend-ajax-y-jso/#ej_07_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Haz una copia del ejercicio anterior en otra carpeta llamada **02_listacompraJSON** y añade estos cambios:
>
> - El fichero **listado.php** leerá los datos de la compra de un fichero y los enviará al cliente en formato JSON. En este caso enviaremos un array de objetos JavaScript, donde cada uno tendrá un único campo con el título del artículo
> - El fichero **lista_compra.html** pedirá el listado por AJAX, como antes, pero ahora lo que recibirá será un array de datos en formato texto, que deberá convertir a JSON y mostrar en el lugar correspondiente de la página.

###### Solución Implementada

- 
- 

listacompra.html

``` html
<!DOCTYPE html>
<html>
    <head>
        <meta charset="UTF-8">
        <script >
            window.onload = function() {
                function verLista() {
                    const xhttp = new XMLHttpRequest();
                    xhttp.onreadystatechange = function() {
                        if (this.readyState == 4 && this.status == 200) {                
                            let contenido = document.getElementById("contenido");
                            let datos = JSON.parse(this.responseText);
                            html = "<ul>";
                            datos.forEach(x => html += "<li>"+x.titulo);
                            html += "</ul>";
                            contenido.innerHTML += html;
                        }
                    }
                    xhttp.open("GET", "listado.php", true);
                    xhttp.send();
                }
                document.getElementById("boton").addEventListener("click", verLista);
            }
            
        </script>
    </head>
    <body>
        <input type="button" id="boton" name="boton" value="Enviar">
        <div id ="contenido">
        </div>
    </body>
</html>
```

listado.php

``` php
<?php
    $articulos = file("listado.txt", FILE_IGNORE_NEW_LINES);
    $lista = array();
    foreach ($articulos as $articulo){
        if (!empty($articulo)){
            $elemento = array('titulo' => $articulo);
            array_push($lista, $elemento);
        }
    }
    echo json_encode($lista);
?>
```

###### Explicación Didáctica y Buenas Prácticas

El backend en {{< g "php" "PHP" >}} serializa estructuras de datos con `echo json_encode($datos);` y la cabecera `header('Content-Type: application/json');`. El cliente frontend parsea el resultado con `JSON.parse()` o `response.json()` para crear elementos HTML de forma segura.

## Envío y actualización asíncrona mediante formularios AJAX {#ej_07_3}

[Ver en Teoría](../../ud06-php/teoria/08-comunicacion-asincrona-frontend-backend-ajax-y-jso/#ej_07_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Haz una copia del ejercicio anterior en otra carpeta llamada **03_listacompraJSONForm** y haz que el fichero **lista_compra.html** tenga ahora, además de lo anterior, un formulario para poder dar de alta nuevos títulos de artículos en la lista de la compra. Cuando enviemos el formulario, desde AJAX crearemos un `FormData` con sus datos y lo enviaremos a otra página **nuevo.php**, que lo añadirá al fichero con la lista de la compra, y redirigirá a **listado.php** para que devuelva la lista actualizada en formato JSON. Al recibir la lista JSON (tras enviar el formulario) se actualizará en *lista_compra.html*. De este modo, la lista se actualizará tanto al pulsar el botón de “Cargar lista” como al enviar el formulario.

###### Solución Implementada

- 
- 
- 

lista_compra.html

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lista de la compra</title>
    <style>
        form {
            border: 2px solid blue;
            padding: 5px;
        }
    </style>
    <script>
        window.onload = function() {
            function cargarLista(){
                const xhttp = new XMLHttpRequest();
                xhttp.onreadystatechange = function() {
                    if (this.readyState == 4 && this.status == 200) {                
                        let elemento = document.getElementById("listado");
                        let datos = JSON.parse(this.responseText);
                        let html = "<h3>Lista cargada desde el botón</h3><ul>";
                        datos.forEach(x => html += "<li>"+x.titulo+"</li>");
                        html += "</ul>";
                        elemento.innerHTML = html;
                    }
                }
                xhttp.open("GET", "listado.php", true);
                xhttp.send();
            }

            function enviarFormulario(evento){
                evento.preventDefault();
                let datos = new FormData(formulario);
                const xhttp = new XMLHttpRequest();
                    xhttp.onreadystatechange = function() {
                        if (this.readyState == 4 && this.status == 200) {                
                            let listado = document.getElementById("listado");
                            let datos = JSON.parse(this.responseText);
                            let html = "<h3>Lista cargada desde el formulario</h3><ul>";
                            datos.forEach(x => html += "<li>" + x.titulo + "</li>")
                            html += "</ul>"
                            listado.innerHTML = html;
                        }
                    }
                    xhttp.open("POST", "nuevo.php", true);
                    xhttp.send(datos);
            }

            document.getElementById("boton").addEventListener("click",cargarLista);
            let formulario = document.getElementById('formulario');
            formulario.addEventListener("submit", enviarFormulario);
        }
        
    </script>
</head>
<body>
    <h1>Lista de la compra</h1>
    <hr>
    
    <form id="formulario">
        <h3>Formulario de alta de nuevos artículos</h3>
        <label for="articulo">Introduce un nuevo artículo: </label>
        <input type="text" id="articulo" name="nuevoArticulo" required>
        <input type="submit" id="submit" value="Enviar">
    </form>
    <hr>
    <button id="boton">Cargar lista</button>

    <div id="listado">
    <div>
    
    
</body>
</html>
```

listado.php

``` php
<?php
    $articulos = file("compra.txt", FILE_IGNORE_NEW_LINES);
    $lista = array();
    foreach ($articulos as $articulo){
        $elemento = array('titulo' => $articulo);
        array_push($lista, $elemento);
    }
    echo json_encode($lista);
?>
```

nuevo.php

``` php
<?php
    if (isset($_POST['nuevoArticulo']) && !empty($_POST['nuevoArticulo'])){
        file_put_contents ('compra.txt', PHP_EOL.$_POST['nuevoArticulo'], FILE_APPEND);
    }
    header('Location: listado.php');
?>
```

###### Explicación Didáctica y Buenas Prácticas

El cliente intercepta el {{< g "evento" "evento" >}} `submit` del formulario con `e.preventDefault()`, empaqueta los campos con `FormData` y envía una petición POST asíncrona hacia `nuevo.php`, recargando a continuación la lista sin pestañeo.

## Modelado de Clases, Herencia y Encapsulamiento en PHP (POO) {#ej_08_1}

[Ver en Teoría](../../ud06-php/teoria/09-programacion-orientada-a-objetos-en-php-poo/#ej_08_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta **08_poo** para los ejercicios de esta sesión. Dentro crea una página llamada **clases.php** con una clase llamada **Persona** que tenga como atributos un DNI, un nombre y un email. Crea un constructor que permita rellenar esos tres atributos, y los *getters* y *setters* correspondientes. Define también un método *Mostrar* para sacar por la página los datos de la persona (en un párrafo, separados por guiones). Define adecuadamente la visibilidad (pública o privada) de cada atributo o método.
>
> Crea una segunda clase llamada **Estudiante** que herede de *Persona*, y añada un atributo llamado *numExpediente*. Crea su constructor, sus *getters* y *setters* y su correspondiente método *Mostrar*.
>
> Fuera de las clases, entre el código HTML de la página, crea un objeto de cada tipo (una *Persona* y un *Estudiante*), con los valores que quieras, llama después a algún setter de cada una para cambiar el valor de algún atributo, y finalmente llama a sus métodos *Mostrar* para que saquen la información de cada uno.

###### Solución Implementada

clases.php

``` php
<?php
class Persona
{
    private $dni;
    private $nombre;
    private $email;
    public function __construct($dni, $nombre, $email)
    {
        $this->dni = $dni;
        $this->nombre = $nombre;
        $this->email = $email;
    }
    public function __get($nombre)
    {
        if ($nombre == 'dni')
            return $this->dni;
        else if ($nombre == 'nombre')
            return $this->nombre;
        else if ($nombre == 'email')
            return $this->email;
    }

    public function __set($nombre, $valor)
    {
        if ($nombre == 'dni')
            $this->codigo = $dni;
        else if ($nombre == 'nombre')
            $this->nombre = $valor;
        else if ($nombre == 'email')
            $this->version = $email;
    }
    public function Mostrar()
    {
        echo "<p>$this->dni, $this->nombre, $this->email";
    }
}
class Estudiante extends Persona
{
    private $numExpediente;
 
    public function __construct($dni, $nombre, $email,$numExpediente)
    {
        parent::__construct($dni, $nombre, $email);
        $this->numExpediente = $numExpediente;
    }
    public function __get($nombre)
    {
        if ($nombre == 'numExpediente')
            return $this->numExpediente;
    }

    public function __set($nombre, $valor)
    {
        if ($nombre == 'numExpedinte')
            $this->codigo = $numExpediente;
    }
    public function Mostrar()
    {
        parent::Mostrar();
        echo ",".$this->numExpediente."</p>";
    }
}

$persona = new Persona("123456789A","Pepe","pepe@edu.es");
$estudiante = new Estudiante("123456789A","Pepe","pepe@edu.es","11111111");
$persona->Mostrar();
$estudiante->Mostrar();
?>
```

###### Explicación Didáctica y Buenas Prácticas

Demostración de los principios de Programación Orientada a Objetos: clase base `Persona` con atributos privados/protegidos, método constructor `__construct()`, métodos accesores (getters y setters), y clase derivada `Empleado` que extiende a la clase padre con `extends` e invoca a `parent::__construct()`.

## Conexión a Base de Datos MySQL con PDO y ejecución de SELECT {#ej_09_1}

[Ver en Teoría](../../ud06-php/teoria/10-acceso-a-bases-de-datos-relacionales-con-pdo/#ej_09_1 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una base de datos llamada *videojuegos* con una tabla *videojuegos* como la del ejemplo anterior, usando *phpMyAdmin*.

###### Solución Implementada

prueba.php

``` php
<?php
    function conectarBD() {
        $host = "localhost";
        $nombreBD = "videojuegos";
        $usuario = "root";
        $password = "";
        $pdo = new PDO("mysql:host=$host;dbname=$nombreBD;charset=utf8",$usuario, $password);
        return $pdo;
    }

    $deportes="aventuras";

    $pdo=conectarBD();
    $consulta = $pdo->prepare("SELECT * FROM videojuegos WHERE genero=:genero");
    $consulta->bindParam(':genero', $deportes);
    if ($consulta->execute())    {
        echo "No hay error<br>";
        while($registro = $consulta->fetch())
        {
            echo $registro['id']."----".$registro['titulo']."<br>";
        }
    }
    else
    {
        echo "Error";
    }
    $consulta = NULL;
    $pdo = NULL;
?>
```

###### Explicación Didáctica y Buenas Prácticas

{{< g "php" "PHP" >}} Data Objects ({{< g "pdo" "PDO" >}}) es la interfaz estándar para interactuar con bases de datos relacionales. Permite definir el DSN de conexión (`mysql:host=localhost;dbname=academia;charset=utf8mb4`), configurar el modo de excepciones con `ATTR_ERRMODE => ERRMODE_EXCEPTION` y recuperar filas como objetos o arrays asociativos.

## CRUD de Videojuegos con Inserción y Formularios vinculados a BD {#ej_09_2}

[Ver en Teoría](../../ud06-php/teoria/10-acceso-a-bases-de-datos-relacionales-con-pdo/#ej_09_2 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Crea una carpeta llamada **02_videojuegos** en tu espacio de trabajo XAMPP. Define dentro una página llamada **form_videojuego.php** que simplemente tenga un {{< g "formulario" "formulario" >}} para dar de alta un videojuego en la base de datos (con los campos del título, género y precio, siendo el género un desplegable con varias opciones predefinidas). El formulario se enviará a **insertar_videojuego.php**, que realizará la inserción recogiendo los datos del formulario. Si todo ha ido bien, redirigirá a **index.php**, que mostrará un listado de videojuegos actualizado. Si algo ha ido mal, redirigirá a **error.php** con el mensaje *Error insertando videojuego*.

###### Solución Implementada

- 
- 
- 
- 

cabecera.php

``` php
<?php
function conectar(){
    $host = "localhost";
    $nombreBD = "videojuegos";
    $usuario = "root";
    $password = "";
    $pdo = new PDO("mysql:host=$host;dbname=$nombreBD;charset=utf8",$usuario, $password);
    return $pdo;
}
?>
<!DOCTYPE html>
<html lang="es">
    <head>
        <!-- cabecera para vaciar la cache -->
        <meta http-equiv='expires' content='0'>
        <meta http-equiv='pragma' content='no-cache'>
        <meta http-equiv="Last-Modified" content="0">
        <meta http-equiv="Cache-Control" content="no-cache, mustrevalidate">

        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background-color:grey;
            }
            nav {
                border:2px   solid black;
            }
        </style>
    </head>
    <body>
        <h1> Lenguaje de marcas - Iniciación a PHP - <?php echo $_SERVER['PHP_SELF']; ?> </h1>
        <nav>
        <p> <a href="./index.php">Index</a> <a href="./form_videojuego.php">Alta videojuego</a> </p>
        </nav>
```

index.php

``` php
<?php
    include "cabecera.php";
    //------------------------------------------
    $pdo = conectar();
    $consulta = $pdo->prepare("SELECT * FROM videojuegos ");

    if ($consulta->execute()) {
        echo "<ol><h2>Listado de todos los videojuegos</h2>";
        while($registro = $consulta->fetch())
        {
            echo "<li>".$registro['titulo']." - " .$registro['genero']." - " .$registro['precio'];
        }
        echo"</ol>";
        $pdo = NULL;
    }else {
        echo "<p>Error</p>";
    }
    
?>
```

form_videojuego.php

``` html
<form action="insertar_videojuego.php" method="POST">
    <p>
        <label for="titulo">titulo:</label>
        <input type="text" name="titulo" required>   
    </p>
    <p>
        <label for="genero">Genero:</label>
        <select name="genero" >
            <option value="tipo1">tipo1</option>
            <option value="tipo2">tipo2</option>
            <option value="tipo3">tipo3</option>
        </select>
    </p>
    <p>
        <label for="precio">precio:</label>
        <input type="text" name="precio" required><br>
    </p>
    <input type="submit" value="Enviar">
</form>
```

insertar_videojuego.php

``` php
<?php
include "cabecera.php";

function insertar($pdo){
    $insercion = $pdo->prepare("INSERT INTO videojuegos(titulo, genero, precio)" .
    " VALUES(:titulo, :genero, :precio)");
    $insercion->bindParam(':titulo', $_REQUEST['titulo']);
    $insercion->bindParam(':genero', $_REQUEST['genero']);
    $insercion->bindParam(':precio', $_REQUEST['precio']);
    return $insercion->execute();
}
//------------------------------------------------------

if (isset($_REQUEST['titulo'])){
    $pdo = conectar();
    if (insertar($pdo)) {
        echo "<h1>Inserción correcta, va a ser redirigido en 3 segundos</h1>";
        header("Refresh:3, url=index.php");
    }else 
        header("Location:error.php");
    $pdo = NULL;
}
?>
```

###### Explicación Didáctica y Buenas Prácticas

Aplicación web conectada a MySQL con listado general de registros y formulario de alta que valida los datos antes de ejecutar sentencias `INSERT INTO`.

## Consultas Preparadas con Parámetros Ligados (Prevenir Inyección SQL) {#ej_09_3}

[Ver en Teoría](../../ud06-php/teoria/10-acceso-a-bases-de-datos-relacionales-con-pdo/#ej_09_3 "Ir al contenido teórico")

> **Nota: Enunciado de la Actividad**
>
> Copia la carpeta anterior a otra que se llame **03_videojuegos** y modifica el archivo **index.php** del ejercicio anterior para añadir un formulario de búsqueda que permita filtrar videojuegos por precio. Si especificamos un precio, se mostrarán sólo los videojuegos que sean más baratos que el precio indicado.

###### Solución Implementada

- 
- 
- 
- 

insertar_videojuego.php

``` php
<?php
function conectar() {
    $host = "localhost";
    $nombreBD = "videojuegos";
    $usuario = "root";
    $password = "";
    $pdo = new PDO("mysql:host=$host;dbname=$nombreBD;charset=utf8",$usuario, $password);
    return $pdo;
}

function insertar($pdo){
    $insercion = $pdo->prepare("INSERT INTO videojuegos(titulo, genero, precio)" .
    " VALUES(:titulo, :genero, :precio)");
    $insercion->bindParam(':titulo', $_REQUEST['titulo']);
    $insercion->bindParam(':genero', $_REQUEST['genero']);
    $insercion->bindParam(':precio', $_REQUEST['precio']);
    return $insercion->execute();
}

if (isset($_REQUEST['titulo'])){
    $pdo = conectar();
    if (insertar($pdo)) 
        header("Location:index.php");        
    else 
        header("Location:error.php");
    $pdo = NULL;
}
?>
```

form_videojuego.php

``` php
<?php include("cabecera.inc"); ?>
<form action="insertar_videojuego.php" method="POST">
    <p>
        <label for="titulo">titulo:</label>
        <input type="text" name="titulo" required>   
    </p>
    <p>
        <label for="genero">Genero:</label>
        <select name="genero" required>
            <option value="Aventura">Aventura</option>
            <option value="Arcade">Arcade</option>
            <option value="Estrategia">Estrategia</option>
        </select>
    </p>
    <p>
        <label for="precio">precio:</label>
        <input type="text" name="precio" required><br>
    </p>
    <input type="submit" value="Enviar">
</form>

<?php include("pie.inc"); ?>
```

index.php

``` php
<?php include("cabecera.inc"); ?>

    <form action="<?php echo $_SERVER['PHP_SELF']; ?>" method="get">
        <label for="precio">Introduce un importe para buscar juegos más baratos</label>
        <input type="number" name="precio" required>
        <input type="submit" value="Enviar">
    </form>
   

    <?php

    function conectar() {
        $host = "localhost";
        $nombreBD = "videojuegos";
        $usuario = "root";
        $password = "";
        $pdo = new PDO("mysql:host=$host;dbname=$nombreBD;charset=utf8",$usuario, $password);
        return $pdo;
    }
    
    $pdo = conectar();

    if (isset($_REQUEST['precio']) && !empty($_REQUEST['precio'])){
        $consulta = $pdo->prepare("SELECT * FROM videojuegos where precio < :precio ");
        $consulta->bindParam(':precio',$_REQUEST['precio']);
        echo "<h2> Listado de los juegos cuyo precio es menor que ".$_REQUEST['precio']." </h2>";
    }else {
        $consulta = $pdo->prepare("SELECT * FROM videojuegos");
        echo "<h2> Listado de todos los juegos </h2>";
    }

    $consulta->execute();

    while($registro = $consulta->fetch())
        echo "<p>".$registro['titulo']." - " .$registro['genero']." - " .$registro['precio'];

    $pdo = NULL;
    
    include("pie.inc"); 
?>
```

academia.sql

``` php
-- phpMyAdmin SQL Dump
-- version 4.8.3
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost
-- Tiempo de generación: 08-11-2018 a las 14:47:54
-- Versión del servidor: 5.7.22-0ubuntu0.16.04.1
-- Versión de PHP: 7.0.30-0ubuntu0.16.04.1

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academia`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `alumnos`
--

CREATE TABLE `alumnos` (
  `dni` varchar(9) NOT NULL DEFAULT '0',
  `nombre` varchar(20) NOT NULL DEFAULT '',
  `apellidos` varchar(30) NOT NULL DEFAULT '',
  `telefono` varchar(9) DEFAULT NULL,
  `poblacion` varchar(20) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Volcado de datos para la tabla `alumnos`
--

INSERT INTO `alumnos` (`dni`, `nombre`, `apellidos`, `telefono`, `poblacion`) VALUES
('11111111', 'Vicente', 'Martínez Martínez', '964567899', 'San Juan'),
('22222222', 'Roberto', 'Hidalgo García', '965567898', 'Muchamiel'),
('33333333', 'Sergio', 'Murcia Pérez', '966787777', 'Villafranqueza'),
('44444444', 'Asunción', 'Pérez Pérez', '965325476', 'Campello'),
('55555555', 'Juan Jose', 'Guarinos Huesca', '965995687', 'Alicante'),
('66666666', 'Alicia', 'Pérez Herrero', '966788887', 'Alicante'),
('77777777', 'Jose', 'Martínez Pujol', '966799999', 'San Juan'),
('88888888', 'Antonio', 'Onrrubia Pérez', '966788888', 'San Vicente'),
('99999999', 'Laura', 'Vegara Garcia', '966787777', 'Agost');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `cursos`
--

CREATE TABLE `cursos` (
  `codigo` int(11) NOT NULL,
  `titulo` varchar(30) NOT NULL DEFAULT '',
  `n_plazas` tinyint(4) NOT NULL DEFAULT '0',
  `precio` int(11) NOT NULL DEFAULT '0',
  `lugar_realizacion` varchar(30) NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Volcado de datos para la tabla `cursos`
--

INSERT INTO `cursos` (`codigo`, `titulo`, `n_plazas`, `precio`, `lugar_realizacion`) VALUES
(1, 'PHP', 9, 300, 'Alicante'),
(2, 'Dreamweaver', 11, 150, 'Campello'),
(3, 'Linux', 19, 200, 'Alicante'),
(4, 'Delphi', 9, 300, 'San Juan'),
(5, 'Oracle', 14, 250, 'Alicante'),
(6, 'CSharp', 12, 100, 'Alicante'),
(7, 'ASP.NET', 20, 200, 'Agost'),
(8, 'J2EE', 21, 300, 'Alicante'),
(9, 'SQL Server', 30, 400, 'Muchamiel'),
(10, 'Lliurex', 10, 500, 'San Juan'),
(11, 'Active Directory', 15, 600, 'San Vicente');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `matriculas`
--

CREATE TABLE `matriculas` (
  `dni` varchar(8) NOT NULL DEFAULT '',
  `codigo` int(11) NOT NULL DEFAULT '0'
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Volcado de datos para la tabla `matriculas`
--

INSERT INTO `matriculas` (`dni`, `codigo`) VALUES
('11111111', 1),
('22222222', 5),
('33333333', 1),
('33333333', 11),
('44444444', 3),
('55555555', 6),
('66666666', 7),
('77777777', 8),
('88888888', 9),
('99999999', 10);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `alumnos`
--
ALTER TABLE `alumnos`
  ADD PRIMARY KEY (`dni`);

--
-- Indices de la tabla `cursos`
--
ALTER TABLE `cursos`
  ADD PRIMARY KEY (`codigo`);

--
-- Indices de la tabla `matriculas`
--
ALTER TABLE `matriculas`
  ADD PRIMARY KEY (`dni`,`codigo`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `cursos`
--
ALTER TABLE `cursos`
  MODIFY `codigo` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
```

###### Explicación Didáctica y Buenas Prácticas

Regla esencial de ciberseguridad: NUNCA concatenar variables del usuario directamente dentro de consultas SQL. Se utiliza `$stmt = $pdo->prepare('INSERT INTO ... VALUES (:titulo, :precio)');` y `$stmt->execute([':titulo' => $titulo, ...])` para que el motor de BD trate los parámetros estrictamente como datos, neutralizando ataques de inyección SQL.
