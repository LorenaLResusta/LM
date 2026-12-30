---
title: "UD6 · Teoría"
weight: 1
bookToc: true
aliases: ["/php/archivos/00_primeros_pasos.html", "/php/archivos/01_elementos_basicos.html", "/php/archivos/02_funciones.html", "/php/archivos/03_arrays.html", "/php/archivos/04_formularios.html", "/php/archivos/05_redirecciones.html", "/php/archivos/06_cookies_sesiones.html", "/php/archivos/07_ajax.html", "/php/archivos/08_poo.html", "/php/archivos/09_bd.html", "/php/index.html"]
---

# UD6 · PHP

Apartados de teoría de la unidad, en orden. Las prácticas de cada apartado están enlazadas al final.

## 1. Primeros Pasos con PHP y Entorno de Servidor {#t-01}

Tema 0: Arquitectura cliente-servidor web, instalación y configuración de XAMPP (Apache, MySQL, {{< g "php" "PHP" >}}), htdocs, primer script y ciclo de vida de una petición.

PHP es un lenguaje de desarrollo web en el lado del servidor. De hecho, es el lenguaje de desarrollo web en el lado del servidor más ampliamente utilizado a día de hoy, y aproximadamente el 80% de las páginas que podamos encontrar en Internet lo utilizan. De ahí la importancia de conocerlo y saberlo utilizar.

### 1. Características principales de PHP {#sec00-1}

PHP es un lenguaje de *script* del lado del servidor. Un lenguaje de *script* es básicamente un lenguaje de programación interpretado o ejecutado “al vuelo”. Es similar a otros lenguajes de *script* en el lado del servidor, como JSP o ASP.NET.

{{< ilustra id="ud06-servidor" alt="El navegador pide una página PHP. El servidor ejecuta el código, consulta la base de datos si hace falta y devuelve solo HTML. El navegador nunca recibe el código PHP." pie="Lo que llega al navegador es el HTML ya hecho: el código PHP se queda en el servidor." >}}

Además, PHP es un lenguaje multiparadigma. Podemos desarrollar aplicaciones siguiendo el paradigma estructurado (bucles y condiciones), modular (funciones) y orientado a objetos. Tiene una sintaxis bastante particular, y diferente a muchos otros lenguajes. Como lenguaje de servidor, a menudo lo utilizaremos intercalado dentro del contenido de una página HTML.

Podemos encontrar gran variedad de sitios web realizados con PHP: tiendas virtuales en las que poder crearnos un carro de la compra y pagar sobre una plataforma de pago de una entidad bancaria, cursos virtuales en plataformas Moodle (CMS hecho en PHP), o páginas web más o menos complejas realizadas directamente en PHP, o con algún gestor de contenidos en PHP como Wordpress o Joomla.

Entre sus principales características, aparte de su popularidad, podemos citar las siguientes:

- Es open source, por lo que podemos acceder a su código y usarlo, modificarlo o distribuirlo.
- Fácil de aprender, si se compara con otros lenguajes de programación como C o Perl.
- Multiplataforma, se puede ejecutar en diversos sistemas operativos. Esta es una diferencia importante con otras tecnologías como .NET (exclusiva de Windows), aunque hay otros lenguajes de servidor que también son multiplataforma, como Java/JSP.
- Permite acceder a diversos sistemas de bases de datos (MySQL, Oracle, PostgreSQL…)
- Admite diversas librerías y entornos para implementar sistemas de comercio electrónico, envío de e-mails, frameworks de desarrollo, etc.

### 2. Recursos necesarios para trabajar con PHP {#sec00-2}

Para poder trabajar con PHP necesitamos un **servidor web** que dé soporte a este lenguaje. Un *servidor web* es una herramienta que permite escuchar peticiones (locales o remotas) que llegan a un puerto del ordenador (normalmente el puerto 80, que es el puerto por defecto), y las procesa mediante algún recurso interno (en nuestro caso, las páginas PHP que alojaremos en dicho servidor), para ofrecer una respuesta a dicha petición. Por ejemplo, podemos solicitar un listado de libros de una base de datos, y en este caso la página PHP que reciba la petición deberá encargarse de conectar a la base de datos, obtener el listado y enviarlo a quien realizó la petición (cliente) en el formato esperado.

Existen varios servidores web que podemos utilizar para trabajar con PHP, siendo los más populares **Apache** y **Nginx**. Además, necesitaremos instalar el propio lenguaje **PHP**, y normalmente será necesario acceder a algún tipo de base de datos.

#### 2.1 Utilizando XAMPP

Para aunar estos tres problemas (servidor web, PHP y base de datos) en una única solución, una alternativa bastante habitual consiste en instalar una herramienta llamada **XAMPP**. Este software incorpora:

- Servidor web Apache
- Servidor de base de datos MySQL
- Lenguaje PHP

Una de las ventajas que ofrecen es que, además de instalar Apache, PHP y MySQL y dejarlo todo integrado, nos proporciona un cliente web llamado **phpMyAdmin** para poder administrar las bases de datos desde Apache. Esto nos vendrá bien para crear o importar las bases desde una interfaz gráfica.

En cuanto a la **versión requerida**, depende un poco del tipo de aplicaciones que queramos desarrollar. Podemos descargar la última versión disponible desde la [web oficial](https://www.apachefriends.org/es/index.html) e instalarla dependiendo de nuestro sistema operativo.

**Linux**

En el caso de Linux, debemos dar permisos de ejecución y ejecutar el archivo *.run* que descarguemos desde algún terminal, con permisos de administrador (*sudo*). Suponiendo que el archivo se llame *xampp-linux-x64-8.1.2-installer.run*, por ejemplo, los pasos son los siguientes (desde la carpeta donde lo hemos descargado):

Terminal / Texto

``` php
sudo chmod +x xampp-linux-x64-8.1.2-installer.run
sudo ./xampp-linux-x64-8.1.2-installer.run
```

**Windows y MacOSX**

En el caso de **Windows** o **Mac OSX** simplemente hay que lanzar el instalador y seguir los pasos, eligiendo las opciones que nos interese instalar (al menos, Apache, MySQL y PHP), si nos dan a elegir. Así es como podemos dejarlo en el caso de Windows, por ejemplo:

<figure>
<figure>
<img src="../../php/archivos/img/01_xampp_windows.png" alt="01_xampp_windows.png" />
</figure>
</figure>

#### El manager de XAMPP

XAMPP proporciona una herramienta *manager* o *panel de control* que nos permite gestionar en todo momento los servicios activos.

En el caso de **Linux** se encuentra en **/opt/lampp/manager-linux-x64.run**. Podemos acceder a la carpeta desde el terminal para ejecutarlo (con permisos de superusuario), o bien crear algún acceso directo en otra ubicación que nos resulte más cómoda.

En el caso de **Windows**, dicho manager está en la carpeta de instalación (típicamente *C:\xampp*), en un archivo llamado *xampp-control.exe*, que podemos ejecutar. En el caso de **Mac OSX**, se habrá creado un acceso en la sección de *Aplicaciones* para poder poner en marcha este manager.

<figure>
<figure>
<img src="../../php/archivos/img/01_xampp_mac1.png" alt="01_xampp_mac1.png" />
</figure>
</figure>

El manager nos permitirá lanzar o detener cada servidor. Para las pruebas que haremos deberemos tener iniciados tanto Apache como MySQL. En Linux y Mac OS X tendrá una apariencia como ésta aproximadamente:

<figure>
<figure>
<img src="../../php/archivos/img/01_xampp_manager.png" alt="01_xampp_manager.png" />
</figure>
</figure>

En el caso de Windows la apariencia es algo diferente, aunque igualmente funcional:

<figure>
<figure>
<img src="../../php/archivos/img/01_xampp_manager_windows.jpg" alt="01_xampp_manager_windows.jpg" />
</figure>
</figure>

Por defecto, Apache estará escuchando en el puerto 80 (o 443 para conexiones SSL), y MySQL en el 3306. Podemos modificar estos puertos en los respectivos archivos de configuración (“*httpd.conf*” y “*my.cnf*”), dentro de las carpetas de la instalación de XAMPP (la ubicación concreta de estos archivos varía entre versiones y entre sistemas operativos).

> [!IMPORTANT]
> : en el caso de Windows, es posible que tengamos que dar permisos de *Control total* al archivo *xampp-control.ini*, que se creará en la carpeta de instalación de XAMPP la primera vez que ejecutemos el *manager*. Esto deberá hacerse para evitar el mensaje de error que puede aparecer al intentar acceder a ese archivo sin permisos por parte de la aplicación.

#### Ubicación de las webs

La carpeta por defecto donde debemos ubicar nuestras webs es la subcarpeta **htdocs** dentro de la carpeta de instalación de XAMPP (típicamente *C:\xampp* en Windows, u */opt/lampp* en Linux). Ahí deberemos colocar las páginas y carpetas que necesitemos, incluso podemos crear una carpeta para cada aplicación.

En realidad, podemos configurar Apache para admitir otras rutas distintas, y alojar así nuestros distintos proyectos en diversas carpetas a nuestra elección. Pero esto queda fuera del alcance de este curso, así que los ejemplos y ejercicios que probaremos los crearemos en carpetas independientes dentro de la carpeta por defecto.

[Ver Solución](/ud06-php/ud06-practicas/)

Descarga e instala XAMPP en tu ordenador. Abre el *manager* y pon en marcha Apache y MySQL para comprobar que arrancan satisfactoriamente. Intenta acceder a la página de inicio (típicamente *http://localhost*, si no has tenido que cambiar el puerto por defecto).

Después, crea la carpeta *prueba* dentro de la carpeta *htdocs* y añade dentro un archivo *index.html* con un mensaje de bienvenida. Prueba a acceder a dicha página (con Apache en marcha) accediendo a *http://localhost/prueba/index.html*.

### 3. Mi primer programa PHP {#sec00-3}

Como comentábamos antes, PHP es un lenguaje con una sintaxis bastante particular. Normalmente los archivos tienen extensión *.php* (aunque más adelante veremos que hay otras alternativas), y dentro de ellos, el código comienza con la expresión `<?php`. Todo lo que esté englobado entre esta expresión y la de cierre `?>` es código PHP, y podemos intercalar tantos bloques de este tipo como queramos en nuestras páginas.

Por ejemplo, esta página `bienvenida.php` carga un contenido HTML y, en medio, define un fragmento de código con un texto de bienvenida que muestra por pantalla:

PHP

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title></title>
</head>
<body>
    <h1>Página de bienvenida</h1>
    <?php
        echo "<p>Bienvenido a esta página</p>";
    ?>
</body>
</html>
```

[Ver Solución](/ud06-php/ud06-practicas/)

En la misma carpeta *htdocs/prueba* del ejercicio anterior, crea una página llamada `informacion.php` y, utilizando la instrucción `echo` de PHP que hemos visto en el ejemplo anterior, muestra algo de información sobre tí, generando algunos párrafos con formato HTML: nombre, aficiones, estudios, etc. Prueba a cargar la página (con el servidor Apache en marcha) y comprueba que el contenido se genera con el formato esperado.

#### 3.1. Esquema de funcionamiento general

¿Cómo hace un servidor web como Apache para, a través de PHP, procesar una petición y generar un contenido para el cliente? Los pasos que se siguen son:

1.  El cliente realiza una petición de un recurso PHP. Típicamente consiste en solicitar una página PHP desde el navegador, a través de un enlace o {{< g "formulario" "formulario" >}}. Por ejemplo, un formulario que envía sus datos a *pagina.php*
2.  El servidor recibe la petición, toma el archivo *pagina.php* y lo interpreta, es decir, lanza el intérprete PHP para ejecutar el código PHP de la página
3.  Se sustituye el código PHP ejecutado por el código HTML que se ha generado en su lugar
4.  Se envía el código HTML generado como respuesta al cliente.

Por ejemplo, al recibir una petición a la página *bienvenida.php* del ejemplo anterior, se lanza el intérprete PHP y se genera el siguiente contenido HTML como resultado, que es lo que se devuelve al navegador:

PHP

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title></title>
</head>
<body>
    <h1>Página de bienvenida</h1>
    <p>Bienvenido a esta página</p>
</body>
</html>
```

Como podemos ver e imaginar, en el navegador NO se puede ver el código PHP del servidor, ya que éste ha sido procesado, interpretado y sustituido por el HTML correspondiente en el servidor.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

{{< animacion titulo="Qué ocurre cuando pides una página PHP" alto="270" >}}
nodos:
  - {id: nav, x: 85, y: 120, t: "Navegador", sub: "tú", forma: pc, w: 120, h: 64, c: 1}
  - {id: web, x: 255, y: 120, t: "Apache", sub: "servidor web", w: 110, h: 64, c: 4}
  - {id: php, x: 410, y: 120, t: "Intérprete PHP", sub: "ejecuta el código", w: 130, h: 64, c: 5}
  - {id: bd, x: 560, y: 120, t: "MariaDB", sub: "datos", forma: cilindro, w: 100, h: 74, c: 2}
  - {id: msg, x: 320, y: 225, t: "", forma: etiqueta, w: 600, h: 30, c: 3}
flechas:
  - {id: f1, de: nav, a: web}
  - {id: f2, de: web, a: php}
  - {id: f3, de: php, a: bd}
pasos:
  - texto: "Escribes `http://localhost/index.php` y el navegador envía una **petición HTTP** al servidor."
    mostrar: [nav, web, f1, msg]
    cambiar: {msg: "GET /index.php"}
    viaje: [{de: nav, a: web, t: "GET", c: 1}]
  - texto: "Apache ve que el fichero acaba en `.php` y **se lo pasa al intérprete PHP**. Apache solo no sabe ejecutarlo."
    mostrar: [php, f2]
    cambiar: {msg: "Apache delega en PHP los ficheros .php"}
    viaje: [{de: web, a: php, t: "index.php", c: 5}]
  - texto: "PHP ejecuta el código. Si hace falta, **consulta la base de datos**."
    mostrar: [bd, f3]
    cambiar: {msg: "PHP pregunta a MariaDB lo que necesita"}
    viaje: [{de: php, a: bd, t: "SELECT", c: 6}, {de: bd, a: php, t: "datos", c: 2, tras: 800}]
  - texto: "El resultado de ejecutar el código es **solo HTML**. El código PHP se queda en el servidor."
    cambiar: {msg: "PHP devuelve HTML puro: el código no sale del servidor"}
    viaje: [{de: php, a: web, t: "HTML", c: 3}, {de: web, a: nav, t: "HTML", c: 3, tras: 800}]
    resaltar: [nav]
  - texto: "El navegador solo recibe HTML y lo dibuja. Por eso **no puedes ver el PHP** con «Ver código fuente»: ya se ejecutó."
    resaltar: [nav, msg]
{{< /animacion >}}

> [!TIP]
> **¿Página en blanco?** Mientras aprendes, pon `ini_set('display_errors', 1); error_reporting(E_ALL);` al principio del fichero para ver los errores. Quítalo al publicar la web.

## 2. Elementos Básicos del Lenguaje PHP {#t-02}

Tema 1: Sintaxis, variables tipadas dinámicamente, tipos primitivos, constantes, operadores aritméticos/lógicos, estructuras de control y mezcla con HTML.

Como hemos visto en el documento anterior, la sintaxis básica para escribir código {{< g "php" "PHP" >}} consiste en un bloque como el siguiente:

PHP

``` php
<?php 
        ...  
        código PHP 
        ... 
        ?>
```

Dentro de los símbolos `<?php` (de apertura) y `?>` (de cierre) pondremos las instrucciones que consideremos. Todo esto puede ocupar una sola línea (para instrucciones simples y cortas) o dividir el código en varias líneas, una por instrucción.

### 1. Sintaxis básica y comentarios {#sec01-1}

Dentro de cada bloque de código PHP que escribamos en una página, debemos tener en cuenta que:

- Cada instrucción en PHP termina siempre en un punto y coma (`;`) que la separa de la siguiente, aunque estén en líneas separadas.
- Los comentarios en PHP se pueden poner de diversas formas.

PHP

``` php
/* Comentario que puede ocupar varias líneas */
// Comentario de una línea
# Otro ejemplo de comentario de una línea
```

Veamos a continuación un ejemplo sencillo de código PHP, embebido dentro de una página HTML. En este caso, creamos unas variables en PHP que almacenan un nombre y un año, y luego mostramos esas variables entre el contenido HTML propiamente dicho:

PHP

``` html
<!DOCTYPE html>
<html lang="es">
<head>
    ...
</head>
<body>
    <h1>Página de prueba en PHP</h1>
    <?php
        // Variables para almacenar el nombre y el año actual
        $nombre = "Nacho Iborra";
        $anyo = 2014;
    ?>
    <p>El autor de esta página es <?php echo $nombre; ?> y está 
    realizada en el año <?php echo $anyo; ?>.</p>
...
```

Observa cómo podemos incluir código PHP en cualquier zona de la página. En la primera, hemos definido dos variables, `$nombre` y `$anyo`, y después, con instrucciones cortas, las hemos mostrado en otras zonas de la página (instrucción `echo`).

Lo que hace el servidor cuando se le solicita esta página es procesarla, detectar el código PHP, ejecutarlo y sustituirlo en la página por el código HTML que éste genera (en el ejemplo anterior, mostrar el valor de las variables en los lugares correspondientes).

Opcionalmente, en el caso de que sólo tengamos instrucciones `echo`, podemos sustituir la estructura `<?php ... ?>` por la estructura `<?= ... ?>` y ahorrarnos la instrucción *echo*. Así, el párrafo que se muestra en el ejemplo anterior lo podríamos poner así:

PHP

``` html
<p>El autor de esta página es <?= $nombre; ?> y está 
realizada en el año <?= $anyo; ?>.</p>
```

También podemos utilizar indistintamente la instrucción `print` en lugar de `echo` para mostrar información por pantalla.

PHP

``` html
<p>El autor de esta página es <?php print $nombre; ?> y está 
realizada en el año <?php print $anyo; ?>.</p>
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **01_elementos_basicos** en tu carpeta de documentos de Apache. En esta carpeta guardarás este ejercicio y los siguientes, ya que serán muchos y así evitamos llenar la carpeta de documentos de demasiadas subcarpetas con ejercicios cortos.

Para este ejercicio, crea un documento en esta carpeta llamado **01_info_basica.php**, similar al del ejemplo anterior, pero mostrando tu nombre y tu año de nacimiento usando variables. Es decir, crearás dos variables para almacenar estos dos datos, y los mostrarás en una frase que diga “Me llamo XXXX y nací en el año YYYY”. Prueba la página en un navegador y echa un vistazo al código fuente, intentando detectar qué contenidos HTML se han generado desde PHP.

### 2. Variables y tipos de datos {#sec01-2}

Como en todo lenguaje de programación, las variables en PHP nos van a servir para almacenar información, de manera que, además de tenerla disponible, podemos modificarla o cambiarla por otra durante el tiempo de ejecución de la aplicación web.

Como hemos visto en el ejemplo anterior, las variables en PHP se definen mediante el símbolo del dólar (`$`) seguido de una serie de letras, números o caracteres de subrayado, aunque no pueden empezar por número. Ejemplos de nombres de variables válidos son: `$nombre`, `$primer_apellido`, `$apellido2`… En las variables, se distinguen mayúsculas de minúsculas, y no hace falta declararlas (es decir, no se indica de qué tipo son, como en lenguajes como C o Java, ni se les reserva memoria de antemano).

Veamos algunos ejemplos de uso de variables:

PHP

``` php
<?php
    $edad = 36;
    $nombre = "Nacho";
    ...
    echo $nombre;
    echo $edad;
?>
```

#### 2.1. Comprobar el estado de las variables

Es posible que, en algún momento de la ejecución del programa, una variable no tenga un valor definido, o queramos eliminar el valor que tiene. Para ello tenemos algunas instrucciones útiles:

- `unset($variable)` permite borrar la variable (como si no la hubiéramos creado)
- `isset($variable)` permite comprobar si una variable existe
- `empty($variable)` permite comprobar si una variable está vacía, es decir, no tiene un valor concreto asignado.

PHP

``` php
<?php
    $dato="Hola";
    unset($dato);       // La variable dato deja de existir
    $dato = "";
    echo empty($dato);  // Diría que es cierto, porque $dato está vacía 
?>
```

#### 2.2. Tipos de datos

Las variables almacenan datos, y esos datos son de un tipo concreto. Por ejemplo, pueden ser números, o textos. En concreto, PHP soporta los siguientes tipos de datos básicos:

- **Booleanos**: datos que sólo pueden valer verdadero o falso (en PHP se representan con las palabras TRUE y FALSE, respectivamente, en mayúsculas).
- **Enteros**: números sin decimales. Los podemos representar en formato decimal (el normal, por ejemplo 79), formato octal (poniendo un 0 delante, por ejemplo 0233) o hexadecimal (poniendo 0x delante, por ejemplo 0x1A3).
- **Reales**: números con decimales. La parte decimal queda separada de la entera con un punto. Por ejemplo, 3.14. También podemos usar notación científica, como por ejemplo 1.3e3, que equivale a 1.3·10<sup>3</sup>.
- **Textos**: se pueden representar entre comillas simples o dobles. Si los representamos con comillas dobles, podemos intercalar variables dentro.

Veamos algunos ejemplos de cada tipo:

PHP

``` php
<?php
    $edad = 20;
    $esMayorEdad = TRUE;
    $nota = 9.5;
    $nombre = "Juan Pérez";

    echo "El alumno $nombre tiene una nota de $nota";
?>
```

Además, en PHP podemos manejar otros tipos de datos algo más complejos, que son:

- **Array**: conjuntos de datos
- **Object**: para programación orientada a objetos, almacena instancias de clases
- **Resource**: para recursos externos, como una conexión a una base de datos
- **null**: es un valor especial para darle a variables que, en un momento dado, no tengan un valor concreto. Así, quedan vacías, sin valor.

#### 2.2.1. Conversiones entre tipos de datos

Si tenemos un dato de un tipo y lo queremos convertir a otro, se tienen una serie de funciones que nos permiten hacer estas conversiones.

- **intval** sirve para convertir un valor (en formato cadena, o real) a entero.
- **doubleval** sirve para convertir un valor a número real.
- **strval** sirve para convertir un valor a una cadena de texto.

Es habitual usarlas cuando le pedimos datos al usuario en un {{< g "formulario" "formulario" >}}. Si por ejemplo le pedimos que escriba su edad en un cuadro de texto, este valor se envía como tipo cadena de texto, no como un número, y luego tendríamos que convertirlo a número entero. Realmente, estas conversiones son automáticas con las últimas versiones de PHP, pero conviene saber que estas funciones existen para poderlas utilizar si es el caso. Veamos otro ejemplo más sencillo, con una variable cadena de texto que convertimos al entero correspondiente:

PHP

``` php
<?php
    $textoEdad='21';
    $edad = intval($textoEdad);
?>
```

#### 2.3. Constantes

Hemos visto que las variables son datos cuyo valor puede cambiar a lo largo de la ejecución de la aplicación. A veces nos puede interesar almacenar otros datos que no queramos que cambien a lo largo del programa. Por ejemplo, si almacenamos el número *pi*, ese valor siempre va a ser el mismo, no lo vamos a cambiar.

Para definir constantes en PHP se utiliza la función `define`, y entre paréntesis pondremos el nombre que le damos a la constante (entre comillas), y el valor que va a tener, separados ambos datos por coma. Después, para utilizar la constante más adelante, usamos el nombre que le hemos dado, pero sin las comillas. Veamos este ejemplo que calcula la longitud de una circunferencia:

PHP

``` php
<?php
    define('PI', 3.1416);
    $radio = 5;
    $longitud = 2 * PI * $radio;

    echo "La longitud de la circunferencia es $longitud";
?>
```

Aunque no es obligatorio, sí es bastante convencional que las constantes tengan todo su nombre en mayúsculas, para distinguirlas a simple vista de las variables (aunque, además, las variables en PHP empiezan por un dólar, y las constantes no).

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página en la carpeta de ejercicios llamada **02_area_circulo.php**. En ella, crea una variable `$radio` y ponle el valor 3.5. Según esa variable, calcula en otra variable el área del círculo (PI \* radio<sup>2</sup>, deberás definir la constante PI), y muestra por pantalla el texto “El área del círculo es XX.XX”, donde XX.XX será el resultado de calcular el área.

#### 2.4. Operaciones

Podemos realizar distintos tipos de operaciones con los datos que manejamos en PHP: aritméticas, comparaciones, asignaciones, etc. Veremos los operadores que podemos utilizar en cada caso.

**Operaciones aritméticas**

Son las operaciones matemáticas básicas (sumar, restar, multiplicar…). Los operadores para llevarlas a cabo son:

| Operador | Significado                 |
|----------|-----------------------------|
| `+`      | Suma                        |
| `-`      | Resta                       |
| `*`      | Multiplicación              |
| `/`      | División                    |
| `%`      | Resto de división           |
| `.`      | Concatenación (para textos) |
| `++`     | Autoincremento              |
| `--`     | Autodecremento              |

El operador . sirve para concatenar o enlazar textos, de forma que podemos unir varios en una variable o al sacarlos por pantalla:

PHP

``` php
$edad = 36;
$nombre = "Nacho";
$texto = "Hola, me llamo " . $nombre . " y tengo " . $edad . " años.";
// En este punto, $texto vale "Hola, me llamo Nacho y tengo 36 años."
$edad++;
echo "El usuario se llama " . $nombre;
```

**Operaciones de asignación**

Permiten asignar a una variable un cierto valor. Se tienen los siguientes operadores:

| Operador | Significado        |
|----------|--------------------|
| `=`      | Asignación simple  |
| `+=`     | Autosuma           |
| `-=`     | Autoresta          |
| `*=`     | Automultiplicación |
| `/=`     | Autodivisión       |
| `%=`     | Autoresto          |
| `.=`     | Autoconcatenación  |

La asignación simple ya la hemos visto en ejemplos previos, y sirve simplemente para darle un valor a una variable.

PHP

``` php
$dato = 3;
```

Los operadores de Auto… afectan a la propia variable, sumándole/restándole/… etc. un valor. Por ejemplo, si hacemos algo como:

PHP

``` php
$dato *= 5;     // Dato = 15
```

**Operaciones de comparación**

Estas operaciones permiten comparar valores entre sí, para ver cuál es mayor, o si son iguales, entre otras cosas. En concreto, los operadores disponibles son:

| Operador | Significado                         |
|----------|-------------------------------------|
| `==`     | Igual que                           |
| `===`    | Idéntico a (igual y del mismo tipo) |
| `!=, <>` | Distinto de                         |
| `!==`    | No idéntico                         |
| `<`      | Menor que                           |
| `<=`     | Menor o igual que                   |
| `>=`     | Mayor o igual que                   |

Lo que se obtiene con estas comparaciones es un valor booleano (es decir, verdadero o falso). Por ejemplo, 5 != 3 sería verdadero, y 4 \<= 1 sería falso.

Además, en versiones recientes de PHP se han añadido algunos operadores adicionales, como el operador *nave espacial* y el operador de comprobación de nulos.

- El operador de nave espacial `<=>` compara dos datos y devuelve -1 si el primero es menor, 1 si es mayor o 0 si son iguales. Tiene un funcionamiento similar a la función *compareTo* que existe en otros lenguajes como Java o C#.

PHP

``` php
$a = 3;
$b = 5;
echo $a <=> $b;     // -1
```

- Por su parte, el operador de comprobación de nulo `??` se emplea para determinar si una variable tiene valor nulo, y ofrecer una alternativa en ese caso:

PHP

``` php
// Mostrará "No existe el dato" si $dato es nulo
echo $dato ?? 'No existe el dato';
```

**Operaciones lógicas**

Estas operaciones permiten enlazar varias comprobaciones simples, o cambiarles el sentido, según el operador. En concreto tenemos estos operadores lógicos en PHP:

| Operador   | Significado      |
|------------|------------------|
| `and , &&` | Operador AND (Y) |
| `or, ||`   | Operador OR (O)  |
| `xor`      | Operador XOR     |
| `!`        | Negación (NO)    |

Ejemplos:

PHP

``` php
echo $n1 >= 0 && $n2 >= 0;
echo $n1 >= 0 || $n2 >= 0;
echo $n1 >= 0 xor $n2 >= 0;
```

El operador de negación invierte el sentido de una comprobación (si era verdadera, la vuelve falsa, y viceversa). Por ejemplo, si queremos ver si una edad no es mayor de edad, podríamos ponerlo así:

PHP

``` php
echo !($edad >= 18);
```

**Precedencia de operadores**

¿Qué ocurre si tenemos varios operadores de distintos tipos en una misma expresión? PHP sigue un orden a la hora de evaluarlos:

1.  Toda expresión entre paréntesis
2.  Autoincrementos y autodecrementos
3.  Negaciones y cambios de signo
4.  Multiplicaciones, divisiones y restos
5.  Sumas, restas y concatenaciones
6.  Comparaciones
7.  Operaciones lógicas (`&&`, `||`)
8.  Asignaciones

Existen, además, otros operadores que no hemos visto aquí, como operadores de bits, conversiones tipo cast, operador ternario… pero no son tan habituales ni importantes.

[Ver Solución](/ud06-php/ud06-practicas/)

Copia el código de abajo y crea la página 03_echo.php e intenta predecir qué resultado va a sacar por pantalla cada instrucción cho de este código PHP. Luego podrás comprobar si estabas en lo cierto probándolo en un navegador.

PHP

``` php
<?php
    $num1 = 3;
    $num2 = 5;
    $num3 = 8;
    $num1 *= 4;

    echo $num1;
    echo $num1 <= $num2;
    echo $num3 > $num1 and $num3 > $num2;
    echo $num3 > $num1 or $num3 > $num2;
    echo $num1 > $num2 xor $num1 > $num3;
    $num3--;
    echo $num3;
    $num3 += $num1;
    echo $num3;
?>
```

#### 2.5. Control de flujo

#### 2.5.1. Estructuras selectivas

A veces nos interesa realizar una operación si se cumple una determinada condición y no hacerla (o hacer otra distinta) si no se cumple esa condición. Por ejemplo, si está vacía una variable querremos hacer una cosa, y si no lo está, hacer otra. Para decidir entre varios caminos a seguir en función de una determinada condición, al igual que en otros lenguajes como Javascript, Java o C, se utiliza la estructura **if..else**:

PHP

``` php
if (condicion)
{
    instruccion1a;
    instruccion2a;
    ...
}
else
{
    instruccion1b;
    instruccion2b;
    ...
}
```

Si queremos elegir entre más de dos caminos, podemos utilizar la estructura *if..elseif.. elseif..* y poner una condición en cada if para cada camino. Por ejemplo, imaginemos que tenemos una variable edad donde almacenaremos la edad del usuario. Si el usuario no llega a 10 años le diremos que no tiene edad para ver la web. Si no llega a 18 años, le diremos que aún es menor de edad, pero puede ver la web, y si tiene más de 18 años le diremos que está todo correcto:

PHP

``` php
$edad = ...
if ($edad < 10)
{
    echo "No tienes edad para ver esta web";
}
elseif ($edad < 18)
{
    echo "Aún eres menor de edad, pero puedes acceder a esta web";
}
else
{
    echo "Todo correcto";
}
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **04_prueba_if.php** en la carpeta de ejercicios del tema. Crea en ella dos variables llamadas `$nota1` y `$nota2`, y dales el valor de dos notas de examen cualesquiera (con decimales si quieres). Después, utiliza expresiones *if..else* para determinar qué nota es la mayor de las dos.

[Ver Solución](/ud06-php/ud06-practicas/)

Modifica el ejercicio anterior en uno nuevo llamado **05_prueba_if.php** añadiendo una tercera nota `$nota3`, y determinando cuál de las 3 notas es ahora la mayor. Para ello, deberás ayudarte esta vez de la estructura *if..elseif..else*.

También disponemos de la estructura **switch..case**, similar a otros lenguajes, para elegir entre el conjunto de valores que puede tomar una expresión:

PHP

``` php
switch($variable)
{
    case 0:
        echo "La variable es 0";
        break;
    case 1:
        echo "La variable es 1";
        break;
    default:
        echo "La variable es otra cosa";
}
```

#### 2.5.2. Estructuras repetitivas o bucles

Para poder repetir código o recorrer conjuntos de datos, al igual que en otros lenguajes de programación, disponemos de algunas estructuras repetitivas o bucles.

Una de ellas es la estructura **for**. Supongamos que tenemos una variable `$lista` con una lista de elementos. Si queremos recorrerla, tenemos dos opciones: la primera es utilizar una variable que vaya desde el principio de la lista (posición 0) hasta el final (indicado por la función `count`):

PHP

``` php
for ($i = 0; $i < count($lista); $i++)
{
    echo $lista[i];         // Muestra el valor de cada elemento
}
```

La segunda alternativa es utilizar una variable que sirva para almacenar cada elemento de la lista. Para esta opción usamos la estructura **foreach**:

PHP

``` php
foreach ($lista as $elemento)
{
    echo $elemento;         // Muestra el valor de cada elemento
}
```

Además, existe una tercera forma de repetir un conjunto de instrucciones: la estructura **while**. Pondremos entre paréntesis una condición que debe cumplirse para que las instrucciones entre las llaves se repitan. Este código cuenta del 1 al 5:

PHP

``` php
$numero = 1;
while ($numero <= 5)
{
    echo $numero;
    $numero++;
}
```

Una variante de la estructura while es la estructura **do..while**, similar a la anterior, pero donde la condición para terminar el bucle se comprueba al final:

PHP

``` php
$numero = 1;
do
{
    echo $numero;
    $numero++;
} while ($numero <= 5);
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **06_contador.php** en la carpeta de ejercicios del tema. Utiliza una estructura *for* para contar los números del 1 al 100 (separados por comas), y luego una estructura *while* para contar los números del 10 al 0 (una cuenta atrás, separada por guiones). Al final debe quedarte algo como esto:

Terminal / Texto

``` php
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15...
10-9-8-7-6-5-4-3-2-1-0
```

#### 2.6. Intercalar control de flujo y HTML

Podemos intercalar bloques de código PHP y bloques HTML, incluso cortando bloques de control de flujo para introducir el código HTML. Por ejemplo:

PHP

``` php
<?php 
  if ($edad < 10) 
      { ?>
   <div class="menor">Eres demasiado pequeño para entrar a esta web</div>
<?php }  elseif ($edad < 18) {  ?>
   <div class="mediano">No eres mayor de edad, pero puedes entrar</div>
<?php } else {  ?>
   <div class="mayor">Todo correcto. Bienvenido</div>
<?php } ?>
```

Sería equivalente a haber hecho un solo bloque PHP que, con instrucciones echo, sacara el contenido HTML, pero a veces es más cómodo poner el HTML directamente.

[Ver Solución](/ud06-php/ud06-practicas/)

Modifica el ejercicio anterior y crea una página llamada 07_contador_intercalar.php añade un encabezado *h1* y párrafos explicativos sobre lo que hace la página, intercalando código HTML y PHP  
Por ejemplo, que te quede algo así:

#### Contadores {#ej_01_7}

Este contador va del 1 al 100:

1,2,3,4,5,6,7,8,9,10,11,12,13,14,15...

Este otro va del 10 al 0:

10-9-8-7-6-5-4-3-2-1-0

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 3. Uso y Definición de Funciones en PHP {#t-03}

Tema 2: Declaración, paso de parámetros por valor y referencia (&), valores por defecto, type hinting, funciones anónimas, modularización con include/require y utilidades estándar.

Al igual que en otros lenguajes de programación (como por ejemplo {{< g "javascript" "JavaScript" >}}), las funciones en {{< g "php" "PHP" >}} nos van a permitir encapsular un conjunto de instrucciones bajo un nombre, y poderlo ejecutar en bloque cada vez que lo necesitemos, simplemente utilizando el nombre que le hayamos puesto a la función.

### 1. Definición de funciones {#sec02-1}

Las funciones en PHP se definen con la palabra `function` (como en JavaScript), seguida del nombre de la función y unos paréntesis. A diferencia de otros lenguajes, en PHP no se distinguen mayúsculas y minúsculas en los nombres de funciones (sí se distinguen en los nombres de variables). Veamos un ejemplo:

PHP

``` php
function saluda()
{
    echo "Hola, buenas";
}
```

En este caso, la función muestra un mensaje de saludo. Podríamos usarla en cualquier lugar de nuestra página PHP con:

PHP

``` php
saluda();
```

y mostraría en la página web el texto “Hola, buenas” en el lugar donde la hubiéramos colocado.

Notar que estos dos fragmentos de código pueden ir en bloques PHP diferentes. Por ejemplo, podemos definir las funciones al inicio del código PHP, y luego llamarlas después:

PHP

``` php
<?php
function saluda()
{
    echo "Hola, buenas";
}
?>
<!DOCTYPE html>
...
<?php
saluda();
?>
```

### 2. Uso de parámetros {#sec02-2}

Como en otros lenguajes, las funciones PHP también admiten unos datos entre los paréntesis, llamados *parámetros*, que sirven para proporcionar datos a la función desde fuera, al llamarla. Por ejemplo, esta función suma los dos datos (numéricos) que se le pasan como parámetros:

PHP

``` php
function suma($a, $b)
{
    echo $a + $b;
}
```

Y para utilizarla, simplemente la llamamos pasándole dos datos numéricos:

PHP

``` php
suma(3, 2.5);
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **02_funciones** en tu carpeta de documentos de Apache, y dentro guarda los ejercicios de esta {{< g "sesion" "sesión" >}}. Crea una página llamada **01_saludo_funciones.php**. Crea en ella una función llamada `saludo($n)`, y pon dentro el código para que saque un saludo con el nombre que se le pase como parámetro. Por ejemplo, “Hola, Nacho”. Después, llama a esta función desde el código PHP para que muestre un saludo en la página con el nombre que quieras.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **02_contador_funciones.php** en la carpeta de ejercicios de la sesión. Crea una función llamada `cuenta($a, $b)` que reciba dos parámetros y vaya contando de un número al otro, separando los números por comas. Después, pruébala en el código PHP haciendo que cuente del 10 al 20.

#### 2.1. Uso de parámetros por referencia

Hemos visto que, entre los paréntesis de las funciones, podemos incluir unos datos llamados argumentos o parámetros. Estos parámetros nos sirven para darle información a la función para poder realizar sus operaciones, como en el ejemplo anterior, donde le pasamos los dos números que tiene que sumar.

En ocasiones nos puede interesar que alguno de esos parámetros sea modificable, es decir, que la función pueda modificar directamente el valor del parámetro. En este caso, debemos pasar el parámetro por referencia, y eso en PHP se consigue anteponiéndole el símbolo & al parámetro. Por ejemplo, la siguiente función calcula la suma de los parámetros \$n1 y \$n2 y guarda el resultado en el parámetro \$resultado, que se pasa por referencia.

PHP

``` php
function sumaNumeros($n1, $n2, &$resultado)
{
    $resultado = $n1 + $n2;
}
```

A la hora de utilizar esta función, tendremos que pasarle tres parámetros, siendo el tercero de ellos una variable que poder modificar y guardar el resultado de la suma:

PHP

``` php
$result = 0;
sumaNumeros(3, 30, $result);
// En este punto, la variable $result vale 33
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **03_intercambia.php** en la carpeta de ejercicios. Añade dentro una función llamada `intercambia` que reciba 2 parámetros numéricos por referencia, y lo que haga sea intercambiar sus valores. Es decir, si recibe el parámetro `$a` y el `$b`, debe hacer que `$a` tome el valor de `$b`, y `$b` tome el valor de `$a`.

#### 2.2. Uso de parámetros por defecto

También podemos incluir en la función parámetros con valores por defecto, de forma que, si no los ponemos, automáticamente toman el valor por defecto que hayamos indicado.

Estos parámetros deben ponerse todos al final, tras los parámetros “obligatorios”, y debemos tener cuidado cuando no rellenamos alguno de ellos, para seguir el orden en que están. Por ejemplo, la siguiente función tiene los parámetros del nombre del alumno, su teléfono, una nota del examen y un año de nacimiento. La nota del examen tiene el valor por defecto de 0, y el año de nacimiento, por defecto es 1995.

PHP

``` php
function datosAlumno($nombre, $telefono, $nota = 0, $aNacimiento = 1995)
{
    ...
}
```

Si utilizamos esta función, tenemos varias alternativas: la primera es utilizarla rellenando todos los parámetros:

PHP

``` php
datosAlumno("Nacho Iborra", "611223344", 8, 1978);
```

La segunda es utilizarla dejando vacío algún parámetro que tenga valor por defecto. En este caso, si no ponemos la nota pero sí el año, entonces el año se asignaría a la nota, porque está en tercera posición en los paréntesis:

PHP

``` php
datosAlumno("Nacho Iborra", "611223344", 1978);
// En este caso, la nota sería 1978, y el año de nacimiento 1995
```

En cambio, si rellenamos la nota, y dejamos vacío el año, entonces el año toma su valor por defecto.

PHP

``` php
datosAlumno("Nacho Iborra", "611223344", 8);
// En este caso, la nota sería 8 y el año de nacimiento 1995
```

En definitiva, si dejamos vacío algún parámetro que no esté al final, los de la derecha ocupan su lugar y se asignan a datos equivocados. En estos casos es mejor dejar vacíos todos, o rellenarlos con un valor por defecto para no descuadrar los demás.

### 3. Retorno de valores {#sec02-3}

Una función, además de hacer operaciones, y poder modificar parámetros, puede devolver un resultado de una operación (que puede ser matemática, una comprobación, etc.). Para hacer que una función devuelva un resultado, se utiliza la palabra `return` seguida del dato a devolver. Por ejemplo, la siguiente función devuelve la suma de los dos números que recibe como parámetros.

PHP

``` php
function sumaNumeros($a, $b)
{
    return ($a+$b);
}
```

Después, desde el código PHP, normalmente asignaremos lo que devuelve la función a alguna variable o expresión:

PHP

``` php
$resultado = sumaNumeros(3, 10);
// Aquí, la variable $resultado valdría 13
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **04_descuento.php** en la carpeta de ejercicios. Crea una función llamada `calculaDescuento` que reciba un parámetro `$precio` con el precio de una compra, y un parámetro opcional llamado `$descuento` con el porcentaje de descuento a aplicar. Si no se pone este segundo parámetro, el valor por defecto será 0. La función devolverá con un *return* el precio con el descuento aplicado. Utiliza después la función desde el código PHP para calcular el descuento de un precio de 250 euros con un 10% de descuento, y el de un precio de 85 euros sin indicar descuento.

#### 3.1. *Type hinting*

A pesar de que PHP es un lenguaje débilmente tipado (es decir, no tenemos que especificar de qué tipo de dato son las variables y parámetros que utilizamos), sí que permite indicar el tipo de dato en los parámetros y tipo de retorno de las funciones, si lo queremos, para “obligar” a que los datos que se pasen y recojan sean de esos tipos.

PHP

``` php
// Comprueba si dos números son iguales
function iguales(int $param1, int $param2): boolean
{
    return $param1 === $param2;
}
```

Puedes obtener más información al respecto [aquí](https://www.php.net/manual/es/language.types.declarations.php).

#### 3.2. Funciones anónimas

Igual que ocurre con otros lenguajes, como JavaScript, podemos definir funciones anónimas. Es decir, funciones sin nombre, que pueden asignarse a una variable, o utilizarse en un punto determinado del programa para invocarlas directamente.

El siguiente ejemplo utiliza la función *array_filter* de PHP, que hace un filtrado de los elementos de un array. Como segundo parámetro, usamos una función anónima que especifica el criterio de filtrado para cada dato `$n` del array: nos quedamos con los números que sean múltiplos de 5:

PHP

``` php
$numeros = [12, 18, 5, 11, 10, 95, 3];
 
$multiplos5 = array_filter($numeros, function($n) {
    return $n % 5 == 0;
});

// $multiplos5 = [5, 10, 95]
```

### 4. Modularizando el código {#sec02-4}

La definición de funciones en PHP es una herramienta poderosa, como en cualquier otro lenguaje, porque nos permite reutilizar un mismo código en varios puntos de la aplicación, invocando varias veces la misma función. Pero… ¿qué ocurriría si queremos invocar una misma función en diferentes páginas PHP de nuestra aplicación? Con lo que hemos visto hasta ahora, tendríamos que volver a definir la misma función en cada página. Afortunadamente, esto no tiene que ser así.

PHP ofrece un mecanismo de inclusión de contenidos en otras páginas PHP a través de cuatro directivas:

- **include fichero**: incluye el contenido del fichero indicado en el actual, en el punto donde se invoca esta directiva. Es básicamente como un *copiar-pegar* del fichero indicado en el punto de inclusión, pero sin repetir el código de nuevo.
- **include_once fichero**: similar al anterior, pero sólo lo incluye si no ha sido incluido ya anteriormente en el fichero (para evitar repetir inclusiones)
- **require fichero**: similar a include, pero emite un error fatal si no se encuentra el fichero indicado (mientras que *include* sólo emite un *warning*, pero sigue cargando la página). Todo dependerá de la importancia del fichero que estemos incluyendo.
- **require_once fichero**: similar al anterior, pero sólo carga el fichero si no ha sido incluido anteriormente.

Podemos utilizar estas directivas para varios fines:

- Definir un mismo contenido común a varias páginas (por ejemplo, mismo encabezado y/o mismo pie de página) e incluirlas en las distintas páginas que lo compartan. Aquí podemos elegir si utilizar *include* o *require*, dependiendo de lo vital que sea el contenido que estemos cargando para el correcto funcionamiento de la página.
- Definir un conjunto de funciones a compartir por varias partes de la aplicación, e incluirlos en las páginas que los necesiten (en este caso, lo normal sería utilizar *require* o *require_once*, ya que de lo contrario intentaríamos usar funciones que no existirían).

Los ficheros incluidos tienen a menudo una extensión especial, que puede ser **.inc** o bien **.inc.php**, para saber que no son fichero autónomos, sino que necesitan ser incluidos en otros.

Por ejemplo, podríamos definir un fichero llamado **funciones.inc** con algunas funciones de uso común:

PHP

``` php
<?php

function saluda()
{
    echo "Hola, buenas";
}

function suma($a, $b)
{
    echo a+b;
}
?>
```

Y después, utilizar este fichero en las páginas que lo necesiten, de este modo:

PHP

``` php
<?php 
include "funciones.inc";
?>
<!DOCTYPE html>
...
<?php
suma(3, 5);
?>
...
```

[Ver Solución](/ud06-php/ud06-practicas/)

A partir del ejercicio anterior divide el código entre dos ficheros, uno llamado **05_funciones.php** donde pondremos todo el código menos la función y el otro **05_funciones.inc** donde pondremos la función. Añade el código necesario para que funcione

### 5. Algunas funciones útiles predefinidas en PHP {#sec02-5}

PHP dispone de multitud de funciones para diferentes propósitos: manejo de textos, conexión con bases de datos, uso de expresiones regulares, etc. Veremos aquí algunos de estos conjuntos de funciones (salvo el de acceso a base de datos, que lo veremos con más detalle más adelante).

#### 5.1. Funciones para manejo de textos

Veamos algunas funciones predefinidas que pueden sernos útiles para manejar datos de texto, como por ejemplo los que nos pueda enviar el usuario desde un {{< g "formulario" "formulario" >}}:

- La función `trim(cadena)` elimina espacios del principio y del final de la cadena, incluyendo tabulaciones o saltos de línea. Es especialmente útil para borrar espacios que se han quedado puestos accidentalmente.

PHP

``` php
$texto = "   Esto es un texto con espacios   ";
$texto2 = trim($texto);
// En este punto, $texto2 vale "Esto es un texto con espacios"
```

- La función `number_format(numero, decimales)` crea un texto mostrando el número indicado, con los decimales que se digan.

PHP

``` php
$numero = 3.14159;
$texto = number_format($numero, 2);
// En este punto, $texto vale 3.14
```

- La función `htmlspecialchars(cadena)` formatea la cadena sustituyendo algunos símbolos especiales (como por ejemplo `&`, `"`, `<`…) por sus correspondientes códigos HTML (`&amp;`, `&quot;`, `&lt;`…)

PHP

``` php
$texto = "if (var1 < var2 && ...";
$textoHTML = htmlspecialchars($texto);
// En este punto, $textoHTML vale "if (var1 &lt; var2 &amp;&amp; ..."
```

- Las funciones `strtoupper(cadena)` y `strtolower(cadena)` convierten toda la cadena a mayúsculas y minúsculas, respectivamente.

PHP

``` php
$texto = "Hola, buenas Tardes";
$textoMayus = strtoupper($texto);
// En este punto, $textoMayus vale "HOLA, BUENAS TARDES"
$textoMinus = strtolower($texto);
// En este punto, $textoMinus vale "hola, buenas tardes"
```

- La función `explode(separador, cadena)` devuelve una lista (array) con todas las partes de la cadena en que se puede dividir cortando por el separador indicado. La función `implode(separador, array)` combina todos los elementos de la lista (array), uniéndolos con el separador indicado.

PHP

``` php
$texto = "uno-dos-tres-cuatro";
$partes = explode('-', $texto);
// En este punto, $partes es una lista o array. En su posición 0 está
// la palabra 'uno', en la 1 está 'dos', en la 2 está '3' y en la 3 
// está 'cuatro'
$texto2 = implode(';', $partes);
// Aquí $texto2 vale 'uno;dos;tres;cuatro'
```

- La función `substr(cadena, comienzo, fin)` obtiene una subcadena de la cadena, a partir de la posición de comienzo indicada hasta (opcionalmente) la posición de fin indicada (si no se pone fin, se toma hasta el final de la cadena).

PHP

``` php
$texto = "Hola, buenas tardes";
$texto2 = substr($texto, 6, 11);
// Aquí $texto2 vale 'buenas'
```

- La función `strcmp(cadena1, cadena2)` compara las dos cadenas viendo cuál es mayor alfabéticamente. Dará un número positivo si la *cadena1* es mayor, negativo si la *cadena2* es mayor, o cero si son iguales. La función `strcasecmp(cadena1, cadena2)` funciona como la anterior, pero sin distinguir mayúsculas y minúsculas (las mayúsculas, si no se indica lo contrario, se consideran menores que las minúsculas).

PHP

``` php
$texto1 = "hola";
$texto2 = "adiós";
$resultado = strcmp($texto1, $texto2);
// Aquí $resultado es > 0, porque "hola" es mayor que "adiós".
```

- La función `strlen(cadena)` indica cuántos caracteres tiene la cadena.

PHP

``` php
$texto = "Hola, buenas tardes";
$caracteres = strlen($texto);
// Aquí $caracteres valdrá 19
```

- La función `strpos(cadena, parte)` indica en qué posición está la primera ocurrencia de la cadena *parte* en la cadena *cadena* (o un número negativo si no se encuentra).

PHP

``` php
$texto = "Hola, buenas tardes";
$posicion = strpos($texto, "buenas");
// Aquí $posicion valdrá 6
```

- La función `str_replace(viejacadena, nuevacadena , cadena)` reemplaza todas las ocurrencias de la cadena *viejacadena* por la cadena *nuevacadena* en la cadena global *cadena*.

PHP

``` php
$errores = "Un téxto de prueba con acento en la palabra téxto";
$corregido = str_replace("téxto", "texto", $errores);
// Aquí corregido vale "Un texto de prueba con acento en la palabra texto"
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **06_manejo_textos.php**. Realiza en ella las siguientes operaciones:

- Crea una variable `$radio` con un radio de circunferencia (el que quieras).
- Crea una variable `$area` y calcula en ella el área del círculo, como has hecho en algún ejercicio anterior (PI \* radio<sup>2</sup>, definiendo la constante PI).
- Crea una variable `$textoResultado` que diga “El área calculada del círculo es” y luego ponga la variable `$area`, mostrando sólo 2 decimales (utiliza la función `number_format`). Muestra luego esta variable por pantalla con un *echo*.
- Crea una variable `$textoResultadoMayus` que convierta el texto anterior a mayúsculas, usando la función `strtoupper`. Muestra también esta variable por pantalla.
- Crea una variable llamada `$textoResultadoModificado` que reemplace la palabra “calculada” por la palabra “obtenida”, usando la función `str_replace`, en la variable `$textoResultado`.
- Averigua la longitud del texto de la variable anterior usando la función `strlen`.
- Averigua en qué posición del texto de la variable anterior se encuentra la palabra “círculo”, usando la función `strpos`.
- Crea una variable `$numeros` que tenga el valor “1,2,3,4,5”, y utiliza la función `explode` para quedarte con los números por separado. Sácalos por pantalla, separados por el signo “+” (“1+2+3+4+5”), y después, intenta sumarlos entre sí y mostrar el resultado de la suma a continuación (al final, te quedará algo como “1+2+3+4+5=15”).

#### 5.2. Funciones para manejo de fechas y horas

Existen algunas funciones que pueden sernos muy útiles para manejar fechas y horas, y poderlas procesar o almacenar correctamente en bases de datos.

- `time()`: nos da el nº de segundos que han transcurrido desde el 1/1/1970. Esto nos servirá para establecer marcas temporales (*timestamps*), o para convertir después esta marca temporal en una fecha y hora concretas.
- `checkdate(mes, dia, año)` comprueba si la fecha formada por el mes, día y año que recibe como parámetros es correcta o no (da un valor de verdadero o falso)
- `date(formato, fecha)` obtiene una cadena de texto formateando la fecha con el formato indicado. Si no se indica ninguna fecha, se le aplicará el formato indicado a la fecha actual. Dentro del formato, podemos usar diferentes patrones, dependiendo del tipo de formato que queramos. Usaremos los símbolos d/D (para día numérico o con letra), m/M (para mes numérico o abreviado), y/Y (año de dos o cuatro dígitos), h/H (hora de 12 o 24 horas), i (minutos), s(segundos), y otras variantes que se pueden consultar en la [documentación oficial](https://www.php.net/manual/es/function.date.php)

PHP

``` php
$fechaActual = time();
$textoFecha = date("d/m/Y H:i:s");
// Suponiendo que $fechaActual sea, por ejemplo, el 3 de noviembre de 2014
// a las 18:23:55, entonces $textoFecha sería '03/11/2014 18:23:55'
$esCorrecta = checkdate(15, 11, 2014);
// La variable $esCorrecta sería FALSE, porque 15 no es un mes válido
```

- `strtotime(texto)` convierte un texto que intenta representar una fecha en una fecha determinada. La fecha se representa en formato *mes/día/año* o *mes-día-año*, normalmente. Esta fecha sería incorrecta porque no existe el mes 21:

PHP

``` php
$fecha = strtotime("21/12/2013");
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **07_ahora.php** en tu carpeta de ejercicios. Saca en la página la fecha y hora actuales en un formato como este: *07 Mar 2022 - 21:55:12*

#### 5.3. Funciones para gestión de expresiones regulares

Al igual que otros lenguajes como JavaScript, desde PHP también podemos utilizar expresiones regulares para procesar ciertos textos y extraer patrones de ellos. La sintaxis de las expresiones regulares es muy similar a la de JavaScript, y se basa en un conjunto de símbolos y expresiones que podemos utilizar para representar los distintos tipos de caracteres de un texto (números, letras, espacios, etc.).

| Símbolo  | Significado                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------|
| `^`      | Se utiliza para indicar el comienzo de un texto o línea                                                         |
| `$`      | Se utiliza para indicar el final de un texto o línea                                                            |
| `*`      | Indica que el carácter anterior puede aparecer 0 o más veces                                                    |
| `+`      | Indica que el carácter anterior puede aparecer 1 o más veces                                                    |
| `?`      | Indica que el carácter anterior puede aparecer 0 o 1 vez                                                        |
| `.`      | Representa a cualquier carácter, salvo el salto de línea                                                        |
| `x|y`    | Indica que puede haber un elemento x o y                                                                        |
| `{n}`    | Indica que el carácter anterior debe aparecer n veces                                                           |
| `{m, n}` | Indica que el carácter anterior debe aparecer entre m y n veces                                                 |
| `[abc]`  | Cualquiera de los caracteres entre corchetes. Podemos especificar rangos con un guión, como por ejemplo `[A-L]` |
| `[^abc]` | Cualquier carácter que no esté entre los corchetes                                                              |
| `\b`     | Un límite de palabra (espacio, salto de línea…)                                                                 |
| `\B`     | Cualquier cosa que no sea un límite de palabra                                                                  |
| `\d`     | Un dígito (equivaldría al intervalo `[0-9]`)                                                                    |
| `\D`     | Cualquier cosa que no sea un dígito (equivaldría a `[^0-9]`)                                                    |
| `\n`     | Salto de línea                                                                                                  |
| `\s`     | Cualquier carácter separador (espacio, tabulación, salto de página o de línea)                                  |
| `\S`     | Cualquier carácter que no sea separador                                                                         |
| `\t`     | Tabulación                                                                                                      |
| `\w`     | Cualquier alfanumérico incluyendo subrayado (igual a `[A-Za-z0-9_]`)                                            |
| `\W`     | Cualquier no alfanumérico ni subrayado (`[^A-Za-z0-9_]`)                                                        |

Algunos símbolos especiales (como el punto, o el +), se representan literalmente anteponiéndoles la barra invertida. Por ejemplo, si queremos indicar el carácter del punto, se pondría `\.` Veamos algunos ejemplos:

| Ejemplo                       | Significado          |
|-------------------------------|----------------------|
| `^\d{9,11}$`                  | Entre 9 y 11 dígitos |
| `^\d{1,2}\/\d{1,2}\/\d{2,4}$` | Fecha (d/m/a)        |

A partir de esa sintaxis, disponemos de las siguientes funciones para procesar expresiones regulares:

- `preg_match(patron, texto)` devuelve 1 si el texto encaja en el patrón

PHP

``` php
$dni = "11223344A";
if (preg_match("/^\d{9}[A-Z]$/", $dni) == 1)
{
    echo "DNI válido";
}
```

- `preg_replace(patron, reemplazo, cadena)` examina la cadena buscando coincidencias del patrón, y reemplaza el texto encontrado por el texto de reemplazo.
- `preg_split(patron, cadena, limite)` devuelve un array o lista de cadenas, resultado de todas las ocurrencias del patrón en la cadena. Podemos especificar opcionalmente un límite de cadenas devueltas.

Además, podemos trabajar con expresiones regulares formando **grupos**. Esto se refiere a que, en un patrón de expresión regular podemos definir partes de esa expresión entre paréntesis, formando lo que se llaman grupos, cuando queremos que, a la vez que se encuentran coincidencias del patrón, se extraigan partes del mismo con información.

Por ejemplo, la siguiente variable tiene una fecha. Utilizamos una expresión regular para extraer el día, mes y año por separado, creando grupos para cada cosa. Como resultado, se obtiene una lista o array donde, en la primera posición, se tiene la fecha completa detectada, y en las siguientes 3 posiciones se tienen los tres grupos identificados (día, mes y año, respectivamente).

PHP

``` php
$fecha = "03-11-2014";
if (preg_match("/^([0-9]{2})-([0-9]{2})-([0-9]{4})$/", $fecha, $partes) == 1)
{
    echo "La fecha completa es " . $partes[0];
    echo "El día es " . $partes[1];
    echo "El mes es " . $partes[2];
    echo "El año es " . $partes[3]; 
} else {
    echo "Formato de fecha no válido";
}
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **08_comprueba_hora.php** en tu carpeta de ejercicios. Crea una variable de texto con una hora en ella (por ejemplo, “21:30:12”), y luego procésala para extraer por separado la hora, el minuto y el segundo, y comprobar si es una hora válida. Por ejemplo, la hora anterior sí debería ser válida, pero si ponemos “12:63:11” no debería serlo, porque 63 no es un minuto válido.

#### 5.4. Funciones para manejo de ficheros

A veces nos puede resultar útil leer un fichero de texto o escribir información en él. Existen multitud de funciones en PHP para abrir un fichero, leerlo línea a línea, o leer o guardar un conjunto de bytes… Vamos a ver aquí sólo algunas de las funciones más útiles para manejo de ficheros.

- `readfile(fichero)` lee un fichero entero y lo vuelca al buffer de salida (es decir, a la página que se está generando, si estamos en una página PHP).
- `file(fichero)` lee un fichero entero y devuelve un array o lista, donde en cada posición hay una línea del fichero
- `file_get_contents(fichero)` lee un fichero entero y lo devuelve en una cadena (no en un array, como la anterior)
- `file_put_contents(fichero, texto)` escribe la cadena de texto en el fichero indicado, sobreescribiendo su anterior contenido si lo tenía. En el caso de que no queramos sobreescribir, sino añadir, pondremos un tercer parámetro con la constante FILE_APPEND.
- `file_exists(fichero)` devuelve TRUE o FALSE dependiendo de si el fichero indicado existe o no
- `filesize(fichero)` devuelve el tamaño en bytes del fichero, o FALSE si no existe

El siguiente ejemplo lee un archivo llamado *libro.txt* (en la misma carpeta que el archivo actual) añade la palabra “Fin” al final y vuelve a guardar su contenido.

PHP

``` php
$fichero = "libro.txt";
if (file_exists($fichero))
{
    $contenido = file_get_contents($fichero);
    $contenido .= "Fin";
    file_put_contents($fichero, $contenido);
}
```

Este mismo ejemplo lo podríamos haber hecho así también, añadiendo la nueva palabra Fin al final de lo existente:

PHP

``` php
$fichero = "libro.txt";
if (file_exists($fichero))
{
      file_put_contents($fichero, "Fin", FILE_APPEND);
}
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **09_copia_seguridad.php**. En la misma carpeta, crea un archivo llamado *datos.txt* con tus datos personales en varias líneas (Nombre, Dirección, Teléfono y E-mail, tuyos o inventados). Haz que la página php lea el archivo y lo guarde en otro llamado *copia_datos.txt*, en la misma carpeta.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 4. Arrays, Manejo de Errores y Ámbito en PHP {#t-04}

Tema 3: Matrices indexadas, asociativas y multidimensionales, foreach, funciones de array, supresión con @, php.ini, die() y excepciones estructuradas (try-catch).

En este documento veremos algunos aspectos adicionales y básicos del uso de {{< g "php" "PHP" >}}, como la gestión de arrays y errores.

### 1. Uso de arrays en PHP {#sec03-1}

Las tablas o arrays nos permiten almacenar varios datos en una sola variable, de forma que podemos acceder a esos datos utilizando distintos tipos de índices. En PHP existen tres tipos de arrays:

- **Numéricos**: la posición que ocupa cada elemento en el array la indica un número, y podemos acceder a esa posición indicando ese número entre corchetes. Las posiciones empiezan a numerarse desde la 0.
- **Asociativos**: la posición que ocupa cada elemento en la lista viene dada por un nombre, y podemos localizar cada elemento a través del nombre que le hemos dado, llamado *clave*
- **Mixtos**: son arrays de varias dimensiones, donde en algunas se utilizan índices numéricos y en otras índices asociativos.

#### 1.1. Arrays numéricos

Estos arrays podemos crearlos de tres formas posibles:

- Indicando entre paréntesis sus elementos, y anteponiendo la palabra `array`

PHP

``` php
$tabla = array('Uno', 'Dos', 'Tres');
```

- Indicando a mano el índice que queremos rellenar, y el valor que va a tener (los índices intermedios que queden sin valor se quedarán como huecos vacíos)

PHP

``` php
$tabla[0] = 'Uno';
$tabla[1] = 'Dos';
$tabla[2] = 'Tres';
```

- Indicando el nombre del array con corchetes vacíos cada vez que queramos añadir un elemento. Así, se añade al final de los que ya existen:

PHP

``` php
$tabla[] = 'Uno';
$tabla[] = 'Dos';
$tabla[] = 'Tres';
```

Después, para sacar por pantalla algún valor, o usarlo en alguna expresión, pondremos el nombre del array y, entre corchetes, la posición que queremos:

PHP

``` php
echo $tabla[1];     // Sacaría 'Dos' en los casos anteriores
```

#### 1.2. Arrays asociativos

En este caso, al crear el array debemos indicar, además de cada valor, la clave que le vamos a asociar, y por la que lo podemos encontrar, separados por el símbolo “=\>”. Por ejemplo, este array guarda para cada nombre de alumno su nota:

PHP

``` php
$notas = array('Manuel García'=>8.5, 'Ana López'=>7, 'Juan Solís'=>9);
```

También podemos rellenarlo, como en el caso anterior, indicando entre corchetes cada clave, y luego su valor:

PHP

``` php
$notas['Manuel García'] = 8.5;
$notas['Ana López'] = 7;
...
```

Después, si queremos sacar la nota del alumno Manuel García, por ejemplo, pondremos algo como:

PHP

``` php
echo $notas['Manuel García'];
```

En este tipo de arrays no podremos usar índices numéricos, porque no hay posiciones numéricas.

#### 1.3. Arrays multidimensionales

Los arrays creados anteriormente son unidimensionales (sólo hay una lista o fila de elementos). Pero podemos tener tantas dimensiones como queramos. Es habitual encontrarnos con arrays bidimensionales (tablas), para almacenar información. En este caso, tendremos un corchete para cada dimensión. Por ejemplo, para crear una tabla como la siguiente…

<figure>
<figure>
<img src="../../php/archivos/img/01_tabla_php.png" alt="01_tabla_php.png" />
</figure>
</figure>

… necesitaremos un código como este:

PHP

``` php
$tabla[0][0] = 34.1;
$tabla[0][1] = 141;
$tabla[1][0] = 36.4;
$tabla[1][1] = 150;
$tabla[2][0] = 33.5;
$tabla[2][1] = 155;
```

También podemos tener arrays multidimensionales de tipo asociativo, o array mixtos (donde algunas dimensiones son numéricas y otras asociativas). Por ejemplo:

PHP

``` php
$tabla2 = 
array(
    array('nombre' => 'Juan García',
        'dni'=> '11111111A',
        'idiomas' => array('inglés', 'valenciano', 'español')
    ),
    array('nombre' => 'Elisa Rodríguez',
        'dni' => '22222222B',
        'idiomas' => array('francés', 'español')
    )
);
```

Podríamos mostrar el segundo idioma hablado por la segunda persona con:

PHP

``` php
echo $tabla2[1]['idiomas'][1];
```

Podemos crear igualmente estos arrays usando corchetes, definiendo lo que queremos en cada dimensión:

PHP

``` php
$tabla2[0]['nombre'] = 'Juan García';
$tabla2[0]['dni'] = '11111111A';
$tabla2[0]['idiomas'][0] = 'inglés';
$tabla2[0]['idiomas'][1] = 'valenciano';
...
```

#### 1.4. Recorrido de arrays[](https://nachoiborraies.github.io/php/md/es/01d#14-recorrido-de-arrays)

Para recorrer arrays unidimensionales podemos utilizar la expresión `foreach`, que nos devuelve el valor de cada posición, independiente de si es un array numérico o asociativo:

PHP

``` php
foreach ($notas as $nota)
{
    echo $nota;
}
```

También podemos usar una estructura `for` que cuente hasta el tamaño del array (función *count*):

PHP

``` php
for($i = 0; $i < count($notas); $i++)
{
    echo $notas[$i];
}
```

Para arrays asociativos, también podemos usar esta instrucción *foreach*, indicando en la parte derecha del *as* dos variables (una para la clave y otra para el valor):

PHP

``` php
foreach ($notas as $alumno=>$nota)
{
    echo "El alumno $alumno tiene un $nota";
}
```

En el caso de arrays bidimensionales numéricos, para recorrer todos los elementos de un array como el de la tabla numérica anterior, necesitaremos un doble bucle (también llamado bucle anidado): uno que recorra las filas, y otro las columnas:

PHP

``` php
// Filas
for ($i = 0; $i < count($tabla); $i++)
{
    // Columnas
    for ($j = 0; $j < count($tabla[0]); $j++)
    {
        echo $tabla[$i][$j];
    }
}
```

#### 1.5. Funciones para arrays

PHP dispone de varias funciones útiles a la hora de manipular arrays. Algunas de las más habituales son:

- **count(array)** nos indica cuántos elementos tiene el array. Es útil para utilizarlo en bucles y saber cuántas repeticiones podemos hacer sobre el array.
- **sort(array)** y **rsort(array)** ordenan y reindexan un array numérico (la segunda en orden decreciente)
- **asort(array)** y **arsort(array)** ordenan y reindexan un array asociativo (la segunda en orden decreciente), por sus valores.
- **ksort(array)** y **krsort(array)** ordenan un array asociativo por sus claves (la segunda en orden decreciente).
- **usort(array, funcion)** ordena un array según la función que defina el usuario como segundo parámetro.
- **uasort(array, función)** igual que usort() pero manteniendo las claves, ya que asort() en un array bidimensional sustituye la clave de la primera dimensión por claves numéricas de indexación estandar
- **array_filter(array, funcion_filtrado)** devuelve un array con los elementos del array original (pasado como parámetro) que pasan la función de filtrado indicada.
- Podemos, además, usar la función **print_r** para sacar la información del array de forma legible

Veamos algunos ejemplos:

PHP

``` php
$numeros = [2, 5, 3, 9, 6];
// Ordenamos un array de enteros de mayor a menor
rsort($numeros);  // [9, 6, 5, 3, 2]

$notas = array('Manuel García'=>8.5, 'Ana López'=>7, 'Juan Solís'=>9);
// Ordenamos un array de alumnos y notas de menor a mayor nota
asort($notas);  // Ana López = 7, Manuel García = 8.5, Juan Solís = 9
print_r($notas);
// Ordenamos un array de alumnos por nombre de menor a mayor
ksort($notas);  // Ana López = 7, Juan Solís = 9, Manuel García = 8.5
print_r($notas);

$numeros = [12, 18, 5, 11, 10, 95, 3];
// Filtramos los múltiplos de 5 del array 
$multiplos5 = array_filter($numeros, function($n) {
    return $n % 5 == 0;
});
// $multiplos5 = [5, 10, 95]
print_r($multiplos5);

$alimentos = array(
    array("nombre" => "Arroz", "precio" => 1.95),
    array("nombre" => "Carne picada", "precio" => 3.45),
    array("nombre" => "Tomate frito", "precio" => 2.15)
);
// Ordenamos array por precio de menor a mayor
usort($alimentos, function($item1, $item2) {
    return $item1["precio"] <=> $item2["precio"];
});
print_r($alimentos);
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **03_arrays** donde colocar los ejercicios de esta sección. Define dentro una página llamada **01_tabla_multiplicar.php** en tu carpeta de ejercicios. Crea en ella un array numérico bidimensional donde en cada fila almacenes la tabla de multiplicar de un número del 0 al 9. Para rellenar el array de dos dimensiones debes utlizar un bucle anidado, no lo rellenes a mano. debería quedarte un array como éste (sin sacar nada por pantalla):

|     |     |     |     |     |     |     |     |     |     |     |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   | 0   |
| 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
| 0   | 2   | 4   | 6   | 8   | 10  | 12  | 14  | 16  | 18  | 20  |
| ... |     |     |     |     |     |     |     |     |     |     |

> [!WARNING]
> Después, recorre la tabla mostrando en la página la tabla de multiplicar de cada número, de forma que te quede algo así:

Terminal / Texto

``` php
Tabla del 0:
0 x 1 = 0
0 x 2 = 0
...
Tabla del 1:
1 x 0 = 0
...
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página llamada **02_coches.php**. Define dentro un array bidimensional mixto donde:

- La primera dimensión sea asociativa. Aquí pondremos matrículas de coches
- La segunda dimensión será numérica. En cada casilla guardaremos la marca, modelo y número de puertas del coche en cuestión. Por ejemplo, el coche con matrícula “111BCD” puede ser un “Ford” (casilla 0), modelo “Focus” (casilla 1) de 5 puertas (casilla 2).

Rellena el array con al menos 3 o 4 coches, y después utiliza las estructuras adecuadas para recorrerlo mostrando los datos de los coches ordenados por matrícula y posteriormente ordenador por marca y modelo.

### 2. Gestión de errores {#sec03-2}

En ocasiones podemos hacer operaciones o utilizar funciones que pueden provocar un error grave en la aplicación. Por ejemplo, una división por cero, o una lectura de un fichero que no existe. Si no controlamos esos errores, se puede “disparar” un mensaje de error en el programa que muestre su mal funcionamiento, o lo que es peor, que revele algún dato privado, como la ubicación de un fichero en el servidor, o algún nombre de usuario o contraseña. Para evitar que ciertas operaciones que puedan causar errores alteren de esa forma el funcionamiento de la aplicación web, existen varias alternativas.

#### 2.1. Uso del operador @[](https://nachoiborraies.github.io/php/md/es/01d#21-uso-del-operador-)

El operador `@` se pone delante de una operación que puede provocar error, de manera que, si lo provoca, el programa no diga nada, no se muestre ningún mensaje. Por ejemplo, si vamos a dividir dos variables sin tener en cuenta que el divisor pueda ser cero, podríamos ponerlo así:

PHP

``` php
$división = @($num1/$num2);
```

#### 2.2. Modificación del archivo php.ini[](https://nachoiborraies.github.io/php/md/es/01d#22-modificaci%C3%B3n-del-archivo-phpini)

Para no mostrar los mensajes de error por pantalla, podemos editar el archivo de configuración de PHP (php.ini), y modificar el parámetro de configuración `display_errors`. Deberemos ponerlo *false*, *off* o “0” (dependiendo de la versión de PHP que tengamos), para desactivar los mensajes de error. Pero deberemos tener en cuenta que, si hacemos esto, se desactivarán para todas las aplicaciones PHP que tengamos en el servidor, por lo que no suele ser una práctica demasiado recomendable.

#### 2.3. Uso de la instrucción *die*

Una tercera forma de controlar los errores que se producen en una página PHP es utilizar una instrucción `die` o `exit` en el caso de que se produzca un error en una instrucción. Por ejemplo, el siguiente código intenta ver si un fichero existe, y si no, muestra el mensaje de error indicado en la instrucción `die`/`exit`:

PHP

``` php
file_exists("fichero.txt") or die ("No se encuentra el fichero");
```

Además, con la función `die` o `exit` deja de ejecutarse el resto de la página, con lo que termina ahí su carga. Se utiliza para instrucciones que sean de vital importancia para el funcionamiento del resto del código, y normalmente al principio de la página para no dejarla con la mitad de contenido. De lo contrario, es mejor utilizar el operador `@` para ocultar errores menos importantes.

#### 2.4. Uso de excepciones

Las excepciones son un mecanismo que podemos emplear para, en el momento en que se produzca un error en alguna parte del código, se capture automáticamente y se pueda tratar en un bloque de código aparte.

Para trabajar con excepciones, debemos colocar todo el código que puede provocar error en un bloque llamado `try`. Si algo falla, automáticamente se salta a un bloque contiguo llamado `catch`, donde podremos tratar el error y sacar el mensaje oportuno. El siguiente ejemplo trata de abrir un fichero, leerlo y guardar el contenido en un array.

PHP

``` php
try
{
    $contenido = file("fich1.txt");
} catch (Exception $e) {
    echo 'Se ha producido un error: ' . $e->getMessage();
}
```

Si se produce cualquier tipo de error (por ejemplo, que no exista el fichero de lectura, o no tengamos permisos para acceder a él), se provoca un error y se va directamente al bloque *catch*, mostrando el mensaje de error. Podemos utilizar la variable de tipo `Exception` que tiene el *catch* como parámetro, y su método `getMessage()` para mostrar el error concreto que se ha producido.

También podemos usar la instrucción `throw new Exception($mensaje)` para provocar una excepción en el caso de que alguna comprobación que hagamos nos dé un resultado incorrecto. Así provocamos un salto al *catch*, o un mensaje de error en la web si no lo hacemos dentro de un try. Se utiliza también para algunas funciones que no provocan excepciones por sí mismas (como por ejemplo, *file_get_contents*), para provocar el error nosotros de antemano con alguna comprobación previa.

PHP

``` php
try
{
    if (!file_exists("fich1.txt"))
    {
        throw new Exception("El fichero de entrada no existe");
    }
    $contenido = file_get_contents("fich1.txt");
    file_put_contents("fich2.txt", $contenido);
} catch (Exception $e) {
    echo 'Se ha producido un error: ' . $e->getMessage();
}
```

[Ver Solución](/ud06-php/ud06-practicas/)

Haz tres copias del *Ejercicio 9* del tema anterior y las llamas, **03_copia_seguridad_arroba.php**, **03_copia_seguridad_die.php** y **03_copia_seguridad_excepciones.php**. En todas ellas, cambia el nombre del fichero *datos.txt* por uno que no exista en la carpeta (por ejemplo, *aa.txt*), y controla el error que puede producirse en cada caso usando una arroba, la instrucción `die` o las excepciones, para ver cómo se controla en cada caso el error y qué hace la página.

### 3. Más sobre variables {#sec03-3}

Existen algunas cuestiones algo más avanzadas sobre el uso de variables en PHP que debemos conocer.

#### 3.1. Variables globales y locales

Veremos más adelante que existen unas variables predefinidas en PHP para ciertas tareas. Por ejemplo, la variable \$\_REQUEST nos permitirá acceder a los datos que el usuario nos envía desde un {{< g "formulario" "formulario" >}}.

Otras variables que podamos crear nosotros, tendrán su ámbito según la zona donde las creemos. Por ejemplo, si creamos una variable dentro de una función, esa variable no existirá fuera de la misma, y no podremos utilizarla. Sin embargo, si creamos una variable fuera de una función, e intentamos acceder a ella dentro, podría parecer que sí es una variable global o externa a la función, pero no es así. Veamos este ejemplo:

PHP

``` php
$numero = 10;
...
function incrementaNumero()
{
    $numero = $numero + 1;
    echo $numero;
}
...
incrementaNumero();
```

Si ejecutamos un código como este, el comando `echo $numero` nos dirá que *numero* vale 1, cuando todo parece indicar que debería valer 11. La razón es que la variable externa `$numero` no es la misma que la variable interna `$numero` de la función. Esta última, al no tener un valor inicial asignado, empieza por 0, y al incrementarse vale 1, pero la variable `$numero` externa sigue valiendo 10, nadie la ha modificado.

Si queremos poder acceder a una variable externa a una función desde dentro de una función, deberemos definir en la función que esa variable es global, de la siguiente forma:

PHP

``` php
$numero = 10;
...
function incrementaNumero()
{
    global $numero;
    $numero = $numero + 1;
    echo $numero;
}
...
incrementaNumero();
```

Ahora, si ejecutamos el código, sí obtendremos lo esperado: que `$numero` vale 11.

#### 3.2. Closures

Los *closures* son un mecanismo vinculado a las funciones anónimas, mediante el cual éstas pueden utilizar elementos externos, tales como variables. Para hacer eso, se emplea la cláusula `use` seguida de la variable (o variables) que se quieren emplear.

PHP

``` php
$numero = 10;
$incrementaNumero = function () use ($numero)
{
    $numero = $numero + 1;
    echo $numero;
};
$incrementaNumero();    // 11
```

#### 3.3. Variables variables

Una funcionalidad muy característica de PHP y que no todos los lenguajes tienen es la posibilidad de definir variables cuyo nombre es a su vez variable. Así, una variable puede tomar su nombre según el valor de otra variable. Por ejemplo:

PHP

``` php
$var1 = "uno";
$$var1 = "otro uno";
```

La variable `$var1` es una variable normal, y guarda el valor “uno”. Sin embargo, la variable `$$var1` tomará su nombre según lo que valga `$var1` (en este caso, se llamaría `$uno`). Para utilizar estas variables en instrucciones tipo *echo*, dentro de comillas dobles, se pone el nombre dinámico (empezando por el segundo dólar) entre llaves:

PHP

``` php
echo "La segunda variable vale ${$var1}";
```

¿Qué utilidades puede tener esto? Puede parecer que es un mecanismo un tanto enrevesado sin demasiada utilidad pero, por ejemplo, puede ser bastante útil para hacer páginas multi-idioma. Así, nos guardaremos en diferentes variables el texto a mostrar en cada idioma, y haremos que se imprima una de ellas en función de algún parámetro adicional o variable.

PHP

``` php
<?php
    $texto_es = "Bienvenido";
    $texto_en = "Welcome";
    $idioma = "es";
    $texto = "texto_" . $idioma;
    echo $$texto;
?>
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una página en la carpeta de ejercicios llamada **04_curriculum.php** donde, utilizando variables variables, muestres parte de tu currículum (por ejemplo, un párrafo con tus estudios y otro con los idiomas que hablas), tanto en español como en otro idioma que elijas.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 5. Procesamiento de Formularios Web con PHP {#t-05}

Tema 4: Superglobales \$\_GET, \$\_POST, \$\_REQUEST, arrays en inputs múltiples (checkboxes/select), autoenvíos a la misma página y subida segura de ficheros con \$\_FILES.

El medio principal que tiene el cliente (navegador) para poder enviar información al servidor son los {{< g "formulario" "formularios" >}}, o mediante enlaces que indican la carga de una determinada página. De cualquiera de las dos formas, se genera una petición al servidor, utilizando el protocolo HTTP, en la que se envían los llamados **datos de formulario**, información adicional que normalmente son los datos que se rellenan en el formulario, de ahí su nombre).

### 1. Las variables \$\_GET, \$\_POST y \$\_REQUEST {#sec04-1}

Para recoger los datos que envían los clientes, tenemos predefinidas diferentes variables en {{< g "php" "PHP" >}}. Por ejemplo, si los datos se envían por método GET (cuando vienen de un enlace, o de un formulario con `method="get"`), podemos recogerlos en una variable llamada `$_GET`. Por el contrario, si se envían por método POST (para formularios con `method="post"`), podremos obtenerlos con la variable `$_POST`. Y tenemos una tercera variable, llamada `$_REQUEST`, que nos servirá para tomar los datos de cualquiera de estos dos métodos (y de otros más que no veremos aquí). Así, lo más habitual será utilizar esta tercera variable, a no ser que queramos restringir la recepción de ciertos datos sólo a métodos GET o POST.

Cualquiera de estas tres variables es un array asociativo, es decir, un conjunto de datos enviados a los que se accede por el nombre de cada campo. Para acceder a un dato concreto de ese conjunto, en general, usaremos los corchetes y dentro, entre comillas, el mismo nombre que hayamos puesto en el atributo *name* del formulario que lo envió. Por ejemplo, si tenemos un formulario como este:

HTML

``` html
<form action="mipagina.php" method="post">
    <label for="login">Login:</label>
    <input type="text" name="login" id="login" size="20"><br>
    <label for="email">E-mail:</label>
    <input type="text" name="email" id="email" size="50"><br>
    <input type="submit" value="Enviar" />
</form>
```

Al enviarlo, en la página *mipagina.php* podríamos acceder al login que haya puesto el usuario cliente mediante:

PHP

``` php
$loginUsuario = $_REQUEST["login"];
```

o también así:

PHP

``` php
$loginUsuario = $_POST["login"];
```

También podemos, antes de acceder a algún dato y dar por supuesto que se ha enviado, comprobar con `isset` si realmente ese dato existe dentro de la variable `$_REQUEST` (si no existe es porque no se ha enviado dicho dato):

PHP

``` php
if (isset($_REQUEST['login']))
    ...
```

Este mecanismo de obtener datos nos servirá para casi todos los campos de formularios, salvo aquellos que puedan devolver múltiples valores, como las listas con selección múltiple, caso que veremos a continuación.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **04_formularios** donde colocar los ejercicios de esta {{< g "sesion" "sesión" >}}. Dentro, crea una subcarpeta llamada **01_libros** con dos páginas PHP:

- **form_libros.php** con un formulario como el que se muestra a continuación. En la lista desplegable deben aparecer los géneros *Narrativa*, *Libros de texto* y *Guías y mapas*.
- El formulario debe enviarse a una página llamada **result_libros.php** que muestre un resumen de lo que se ha enviado por el formulario, y tenga un enlace para volver al formulario anterior

<figure>
<figure>
<img src="../../php/archivos/img/02_formulario_libros.png" alt="02_formulario_libros.png" />
</figure>
</figure>

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una subcarpeta llamada **02_departamentos** en tu carpeta de ejercicios. Dentro, crea estas dos páginas PHP:

- **form_dep.php** con un formulario que mostrará una lista desplegable con 4 nombres de departamento: INFORMÁTICA, LENGUA, MATEMÁTICAS e INGLÉS.
- Debajo crea una lista de seleccióm multiple con los mismos datos de antes y la llamas **departamentos\[\]**
- El formulario se enviará a la página **presupuesto.php** que deberá recoger el departamento indicado por el usuario y le indicará el presupuesto asignado: INFORMÁTICA = 500 euros, LENGUA = 300 euros, MATEMÁTICAS = 300 euros, INGLÉS: 400 euros
- En el caso de la seleccion múltiple mostrara la lista de departamentos y la suma del presupuesto asignado INFORMÁTICA, LENGUA, y MATEMÁTICAS = 1100 euros

### 2. Algunos envíos especiales {#sec04-2}

En esta sección veremos cómo recoger datos que se envían de algún modo especial, como campos múltiples, ficheros, o datos a través de enlaces.

#### 2.1 Recogida de campos múltiples

En el caso de campos con múltiples valores enviados (por ejemplo, una lista de selección múltiple), el campo del formulario tendrá este aspecto:

HTML

``` html
<form...>
    ...
    <select multiple name="personas[]" size="5">
        <option value="Juan Rodríguez">Juan Rodríguez</option>
        ...
    </select>
...
```

Al enviarse, recogeremos los elementos enviados en una variable que podremos recorrer con un foreach o una estructura similar:

PHP

``` php
$personas = $_REQUEST['personas'];
foreach ($personas as $persona)
{
    ...
}
...
```

#### 2.2. Envío de datos mediante enlaces

Hemos dicho que a través de los enlaces también podemos enviar datos al servidor. Normalmente, los enlaces no envían nada más que la página o recurso que queremos ver (por ejemplo, http://www.google.es). Pero también podemos añadir, al final de la URL, nombres de parámetros y sus respectivos valores, separados por el símbolo &, como si los enviáramos desde un formulario. Así, si quisiéramos “simular” el envío del formulario anterior para un usuario con login “usu1” y e-mail “usu1@gmail.com”, pondríamos un enlace así:

HTML

``` html
<a href="mipagina.php?login=usu1&email=usu1@gmail.com">
    Enviar datos
</a>
```

Estos datos podremos recogerlos a través de las variables `$_GET` o `$_REQUEST` (el método *POST* no se emplea en los enlaces):

PHP

``` php
$mailUsuario = $_GET["email"];
```

[Ver Solución](/ud06-php/ud06-practicas/)

Copia el ejercicio anterior a una carpeta llamada **03_form_depto** Modifica el ejercicio anterior, creando una página más llamada **form_dep2.php** que, en lugar de un formulario con la lista desplegable, muestre al usuario 4 enlaces con los 4 nombres de departamento. Los enlaces deben enviar (todos) a la página presupuesto.php, indicando cuál es el departamento seleccionado, para que obtengamos el mismo resultado que con el formulario anterior.

#### 2.3. Envíos a la propia página

Es habitual también encontrarnos con formularios cuyo *action* apunta a la misma página del formulario. Después, con código PHP (con instrucciones if..else), podemos distinguir si queremos cargar una página normal, o si hemos recibido datos del formulario y hay que procesarlos.

En cualquier caso, para poder hacer que un formulario se envíe a su propia página, podemos directamente poner el nombre de la misma página en el action (por ejemplo, `action="mipagina.php"`), pero si más adelante decidimos cambiar el nombre del archivo, corremos el riesgo de olvidarnos cambiar el formulario también. Para evitar este problema, contamos en PHP con una variable llamada `$_SERVER['PHP_SELF']`, con lo que bastaría con poner esa variable en el action del formulario :

PHP

``` html
<form action="<?php echo $_SERVER['PHP_SELF']; ?>" method="post">
...
</form>
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta y la llamas **04_presupuesto**, crea dentro una página llamada **04_presupuesto.php** que tenga el formulario con la lista desplegable de departamentos, y se llame a sí misma para calcular el presupuesto según lo que se envíe por su propio formulario.

#### 2.4. Subir ficheros al servidor

Otra forma de comunicación entre cliente y servidor es la subida de archivos del cliente al servidor como parte de un formulario. Para ello, añadimos al formulario un campo *input* de tipo *file*. Además, debemos añadir a la etiqueta *form* el atributo `enctype`, con el valor `multipart/form-data` para hacer saber al navegador y al servidor que en ese formulario se van a enviar los datos de un archivo.

HTML

``` html
<form action="pagina.php" method="post" enctype="multipart/form-data">
    ...
    <input type="file" name="fichero" />
```

El tamaño máximo permitido del fichero a subir se puede establecer en el archivo *php.ini* (propiedad `upload_max_filesize`), o añadiendo un campo oculto (`type="hidden"`) en el formulario, con nombre `MAX_FILE_SIZE` y el máximo tamaño permitido, en bytes.

HTML

``` html
<form action="pagina.php" method="post" enctype="multipart/form-data">
    <input type="hidden" name="MAX_FILE_SIZE" value="20000" />
    <input type="file" name="fichero" />
```

Una vez recibido el formulario por el servidor, el fichero se almacena en una carpeta temporal, y debemos moverlo a su ubicación definitiva con la función `move_uploaded_file`. La variable global `$_FILES` contiene toda la información de los archivos que se han subido con el formulario. Un típico código de subida podría ser:

PHP

``` php
if (is_uploaded_file ($_FILES['fichero']['tmp_name'])) 
{
   $nombreDirectorio = "ficheros/";
   $idUnico = time();   
   $nombreFichero = $idUnico . "-" . $_FILES['fichero']['name']; 
   move_uploaded_file ($_FILES['fichero']['tmp_name'], $nombreDirectorio . 
                       $nombreFichero); 
} else
   print ("No se ha podido subir el fichero\n");
```

Además de la clave *name*, la variable `$_FILES` también permite localizar otra información del fichero subido, como el tipo de archivo (clave `type`), o el tamaño (clave `size`). En el código, la variable `$idUnico` se utiliza para no sobreescribir archivos con el mismo nombre, sino ponerles una marca temporal como prefijo para almacenar un histórico. Pero podría evitarse la variable y sobreescribir archivos que se llamen igual:

PHP

``` php
if (is_uploaded_file ($_FILES['fichero']['tmp_name'])) 
{       
   $nombreDirectorio = "ficheros/";     
   move_uploaded_file ($_FILES['fichero']['tmp_name'], $nombreDirectorio . 
                       $_FILES['fichero']['name']); 
} else
   print ("No se ha podido subir el fichero\n");
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea en tu carpeta de ejercicios una subcarpeta llamada **05_ficheros**. Dentro, crea un formulario llamado **form_imagen.php** que permita seleccionar un archivo y subirlo a una página llamada **subir_imagen.php**. Además del campo para la imagen, añadiremos un campo de texto para indicar el título de la imagen. En la página *subir_imagen.php* comprobaremos que el fichero subido es una imagen, y si lo es, lo copiaremos a una subcarpeta *imgs* y mostraremos la imagen subida en la misma página *subir_imagen.php*, junto con su título.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 6. Redirecciones HTTP e Inclusiones Modulares {#t-06}

Tema 5: Cabeceras HTTP con header('Location: ...'), buffer de salida, estructuración en plantillas con cabecera.inc y pie.inc, y control de flujo entre vistas.

{{< g "php" "PHP" >}} también dispone de instrucciones para permitir incluir el contenido de un documento en otro como parte de la respuesta a un cliente, o redirigir a otra página si es necesario.

### 1. Redirigir a otra página {#sec05-1}

Las redirecciones se producen cuando desde el cliente accedemos a una página que está preparada para, según ciertas condiciones, enviarnos a otra. Por ejemplo, si intentamos acceder a una zona restringida y no estamos logueados en el servidor, lo normal es que se nos redirija a la página de login para que entremos con nuestro usuario y contraseña.

La redirección de una página a otra se hace aprovechando el protocolo HTTP, mediante una de sus cabeceras, llamada *Location*. Usaremos el comando `header` para acceder a las cabeceras HTTP, y dentro pondremos la cabecera *Location*, junto con la página a la que queremos redirigir. Por ejemplo, si queremos redirigir a la página *login.php* de nuestra web, pondríamos algo como:

PHP

``` php
header("Location:login.php");
```

> [!NOTE]
> : es importante recalcar que las redirecciones deben hacerse *antes* de escribir cualquier contenido por el buffer de salida, es decir, antes de generar cualquier tipo de contenido HTML que enviar al navegador.

También podemos añadir algo más de información con la redirección. Por ejemplo, redirigir pasados X segundos, para así mostrar algún mensaje de advertencia en la página, y que el usuario sepa que va a ser redirigido. Para ello se utiliza la cabecera *Refresh*, indicando el tiempo en segundos a esperar, y un atributo *url* con la página a la que redirigir (si no se pone esto, se recarga la misma página pasado ese tiempo, lo que puede ser útil, por ejemplo, para actualizar resultados deportivos). El siguiente código redirige a *index.php* pasados 5 segundos, mostrando un mensaje de redirección.

PHP

``` php
header("Refresh:5; url=index.php");
...
echo '<p>En breve le redirigiremos a la página principal.</p>';
```

Una de las utilidades prácticas que tiene esta característica es la de poder enviar al usuario a otro recurso si no se cumplen ciertas condiciones. Por ejemplo, si los datos de un {{< g "formulario" "formulario" >}} no son correctos. Así, podríamos utilizar funciones como `isset` o `empty` (entre otras, como la comprobación de expresiones regulares) para determinar si los datos recibidos son correctos y, en caso contrario, redirigir a una página de error o al propio formulario de nuevo:

PHP

``` php
if (!isset($_REQUEST['login']) || empty($_REQUEST['login']))
{
    header("Location:login.php");
}
...
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **05_redirecciones** donde ubicar los ejercicios de esta {{< g "sesion" "sesión" >}}. Copia en ella la carpeta *01_libros* de la sesión anterior, y modifica la página *result_libros.php* para que, si el texto a buscar que le llega del formulario está vacío, o no le han llegado datos del formulario (por ejemplo, porque hemos cargado esta página directamente, sin pasar por el formulario), redirija a la página *form_libros.php* para rellenar los datos.

Trata de mostrar un mensaje de error en color rojo, en el formulario, indicando que “Debes rellenar todos los campos antes de enviar el formulario”.

En el caso de que algún campo se envie vacio muestra en **result_libros.php** un mensaje de color rojo donde digas que hay datos sin rrellenar y a los 3 segundos redireccionas al formulario

#### 1.1. Más sobre las redirecciones

A la hora de trabajar con redirecciones, conviene tener en cuenta algunas cosas. Para empezar, no conviene abusar de ellas, ya que los buscadores suelen castigar este hecho si se hace con frecuencia, penalizando el posicionamiento de la web. Además, reduce el rendimiento al estar haciendo nuevas peticiones para cargar otra página

Además, es recomendable también hacer una llamada a `die()` o `exit()` tras una redirección, para evitar que se siga ejecutando el resto de la página. Por ejemplo, en el siguiente código, aunque fallen todas las comprobaciones, sólo se va a ejecutar la última redirección, porque se sigue interpretando el código de la página y PHP se queda con la última redirección que ha encontrado:

PHP

``` php
if (....)
    header("Location:pag1.php");

if (....)
    header("Location:pag2.php");

if (....)
    header("Location:pag3.php");
```

Para evitar esto, podemos llamar a `die()` justo después de cada redirección. Así, al encontrar una redirección ya deja de ejecutarse el resto de la página:

PHP

``` php
if (....)
{
    header("Location:pag1.php");
    die();
}

if (....)
{
    header("Location:pag2.php");
    die();
}

if (....)
{
    header("Location:pag3.php");
    die();
}
```

### 2. Incluir páginas dentro de otras {#sec05-2}

La inclusión de contenido externo es una funcionalidad importante para, por ejemplo y sobre todo, no tener que estar repitiendo código en diferentes páginas. Así, podríamos tener una página *cabecera.php* con el encabezado de nuestra página web (bloque head, logo de la empresa y menú de navegación principal):

HTML

``` html
<!DOCTYPE html>
<html lang="es">
    <head>
        ...
    </head>
    <body>
        <img class="logo" src="imgs/logoempresa.jpg" />
        <ul class="menuNavegacion">
            <li><a href="inicio.php">Inicio</a></li>
            <li><a href="noticias.php">Noticias</a></li>
            ...
        </ul>
```

Después, podríamos incluir este fichero *cabecera.php* en cada página de nuestra web, para así tener la misma cabecera en todas, y modificar simplemente el contenido de la página. Para ello, ya hemos visto en documentos anteriores que podemos utilizar las instrucciones o directivas `include`, `include_once`, `require` o `require_once`.

PHP

``` php
<?php include('cabecera.php'); ?>
    <div class="principal">
    ...
    </div>
    ...
</body>
</html>
```

Cuando incluimos un documento en otro, el funcionamiento es como si copiáramos y pegáramos literalmente todo el código fuente del fichero incluido en el fichero destino. Pero tenemos la ventaja de que, de este modo, si queremos hacer algún cambio (por ejemplo, añadir más opciones al menú de la cabecera), se cambiaría el fichero *cabecera.php* y automáticamente se actualizarían los demás donde se incluye.

Ya hemos explicado en un documento anterior las principales diferencias entre estas cuatro directivas, pero las volvemos a recordar aquí:

- Las directivas **include** e **include_once** provocan una advertencia si no se encuentra el archivo a incluir, mientras que **require** y **require_once** producen un error fatal que cuelga la página (son más restrictivas estas últimas). Usaremos las primeras para incluir contenido que no sea crítico para el funcionamiento de la página, y las segundas para contenido esencial que debe estar presente.
- Las directivas acabadas en *\_once* incluyen el documento si no se ha incluido ya previamente con otra directiva include o require. Esto es habitual cuando incluimos ficheros que, a su vez, incluyen otros, y otros… Es posible que en estos casos alguna de las inclusiones afecte a un fichero que pensábamos incluir, y ya está incluido.

Lógicamente, de la misma forma que hemos incluido la cabecera, también podríamos tener otro fichero *pie.php* con el pie de página (cierre de etiquetas, marco legal, copyright, etc.), e incluirlo también en todas las páginas. Por último destacar que, a la hora de incluir páginas dentro de otras, se suele utilizar la siguiente convención:

Si la página incluida no es una página completa por sí misma (sino que necesita de otras para completarse), o es una librería de funciones PHP para poder utilizar en la página donde se incluye, el archivo suele tener extensión *.inc* o *.inc.php*. Así, por ejemplo, la cabecera anterior no sería una página completa por sí misma, y debería haberse llamado *cabecera.inc*. De la misma forma, si hacemos un conjunto de funciones para acceder a una base de datos, y lo queremos incluir es un archivo PHP para usar esas funciones, el archivo debería llamarse, por ejemplo, *libreria.inc*.

[Ver Solución](/ud06-php/ud06-practicas/)

Copia la carpeta del ejercicio de libros anterior con el nombre 02_libros. Añade en la carpeta un nuevo archivo llamado *cabecera.inc*, con la cabecera de las dos páginas web (el *html*, *head*, algún estilo {{< g "css" "CSS" >}} como color de fondo o tipo de letra, y algún logo en el body que encuentres por Internet relacionado con el mundo de los libros). Después, haz que las otras dos páginas (*form_libros.php* y *result_libros.php*) incluyan la nueva cabecera y quiten las suyas propias, para compartir cabecera.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una subcarpeta llamada **03_formulario**. Dentro, crea un formulario llamado **formulario.php** que permita introducir un nombre, un email y subir un fichero con una imagen a la misma página *formulario.php*.

El fichero de imagen debes guardarlo en una subcarpeta llamada *fotos*, que debes crear previamente. Además, debes comprobar si se ha enviado el formulario o no.

Debes comprobar que se envían todos los campos del formulario; si algún campo está vacío debes redirigir a una página *error.php*, donde mostrarás un mensaje personalizado según el campo que esté vacío. Por ejemplo, si el campo *nombre* está vacío debes mostrar el mensaje “Debes indicar tu nombre”. El mensaje personalizado lo puedes enviar mediante un enlace: *error.php?mensaje=Debes indicar tu nombre*. Además, la página de *error.php* mostrará un enlace que permitirá volver a la página formulario.php

Si se han rellenado todos los campos, debes mostrar el valor de los campos enviados e insertar la imagen en la página.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

> [!WARNING]
> **Error típico:** `headers already sent`. Has enviado algo, aunque sea un espacio o una línea vacía antes de `<?php`, y ya no se puede redirigir ni crear la cookie. Las cabeceras siempre van primero.

## 7. Persistencia de Estado: Cookies y Sesiones en PHP {#t-07}

Tema 6: Gestión de {{< g "sesion" "cookies" >}} con setcookie() y \$\_COOKIE, ciclo de vida de sesiones con session_start() y \$\_SESSION, carritos de compra y autenticación de usuarios.

Veremos ahora dos mecanismos para intercambiar variables entre cliente y servidor: las cookies y las sesiones.

### 1. Cookies {#sec06-1}

Las cookies son básicamente un texto que se intercambian navegador y servidor entre distintas peticiones, con información acerca de las mismas y de lo que se ha estado haciendo. Al cerrar el navegador o la conexión, éste se guarda en ficheros locales dicha información, para poder seguir compartiéndola en futuras visitas. Sin embargo, las cookies tienen una fecha de caducidad preestablecida (dependiendo de la cookie), y pasado ese tiempo (salvo que se renueve con una nueva visita a la página), caducan y desaparecen.

La principal utilidad de las cookies es recordar a los usuarios que acceden a una web, y las cosas que hacen, pero esta capacidad también sirve para que otros rastreen esa actividad y puedan interceptar información delicada (como usuarios y contraseñas). Por ello, actualmente los navegadores permiten desactivar y/o borrar las cookies, y los sitios web que las utilizan están obligados a avisar a los usuarios de ello. Como programadores web, las cookies deben usarse para almacenar información no relevante del usuario (preferencias del sitio, lugares favoritos o, como mucho, el login para que no lo tenga que volver a escribir, pero no el password).

Hay que tener en cuenta, además, ciertos aspectos relacionados con las cookies:

- Son independientes para cada servidor, es decir, el navegador almacena y gestiona de forma separada las cookies de cada sitio web que visitamos, y unas no tienen nada que ver con otras.
- No se pueden transmitir virus, ni acceder al disco duro, desde las cookies. Es el navegador quien controla sus propios ficheros de cookies y quien los gestiona.

Ahora que ya sabemos un poco más sobre las cookies, veamos cómo crearlas y mantenerlas en {{< g "php" "PHP" >}}. Para crear una cookie se empleará la función `setcookie`, a la que le pasaremos como parámetros el nombre de la cookie, su valor, y el tiempo en que expirará, desde ahora. Este último dato suele utilizar la función time() para contar el tiempo desde ahora, y añadirle los segundos que queramos. Si ponemos 0 o no ponemos nada, durará hasta que el usuario termine su sesión (cierre sesión, o cierre el navegador). Si ponemos un valor negativo o pasado, la cookie se borrará. Esto se usa para borrar a mano las cookies y no esperar a que lo haga el navegador.

Veamos un ejemplo donde creamos una cookie llamada *colorFavorito* con un color hexadecimal que luego podríamos usar, por ejemplo, para establecer ese color de fondo para el usuario. Asignaremos a la cookie una vida de 1 hora (3600 segundos):

PHP

``` php
setcookie("colorFavorito", "#432FA1", time()+3600);
```

Si más adelante queremos consultar esta cookie (para extraer el color y poderlo poner como estilo, por ejemplo), usaremos el array predefinido `$_COOKIE`, pasándole entre corchetes el nombre de la cookie, y obtendremos el valor asociado a la misma.

PHP

``` php
$color = $_COOKIE["colorFavorito"];
echo "<style>body { background-color: " . $color . "; }</style>";
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta **06_cookies_sesiones** para los ejercicios de esta sesión, y dentro una subcarpeta **01_preferencias** con las siguientes páginas PHP:

- **preferencias.php** con un {{< g "formulario" "formulario" >}} que le pida al usuario su nombre y su color favorito (a elegir de una lista desplegable, o con el control input type=”color” de {{< g "html5" "HTML5" >}}). El formulario deberá enviarse a *guarda_prefs.php*.
- **guarda_prefs.php** que recogerá los datos del formulario anterior, y los guardará en dos cookies llamadas *nombreusu* y *colorusu*, con 5 minutos de duración. Esta página redirigirá (con *header*) a la página *index.php* una vez almacenadas las cookies.
- **index.php** que, si hay cookies guardadas del usuario, mostrará una página con el color de fondo preferido y un mensaje personalizado de bienvenida (por ejemplo, “Bienvenido, Nacho”). Si no hay cookies guardadas, mostrará una página con fondo blanco y el mensaje “Página de inicio”. En cualquiera de los dos casos, habrá un enlace para ir al formulario preferencias.php.
- añade una página **borrar_prefs.php** que elimine las preferencias (cookies) del usuario actual, y redirija a *index.php*. Pon un enlace “Borrar preferencias” en el *index.php* que llame a esta página, pero que se muestre sólo cuando el usuario actual tenga preferencias guardadas.

### 2. Sesiones {#sec06-2}

Las sesiones son otro mecanismo de intercambio de información entre navegador y servidor, cuyo tiempo de vida es igual a toda la visita de un usuario a una web (en cuanto el usuario cierra sesión, desconecta o cierra el navegador, se pierde la información). Al igual que ocurre con las cookies, las sesiones que tengamos en dos sitios web diferentes son independientes entre sí, al igual que las sesiones que tengan dos usuarios diferentes en un mismo sitio web.

Las principales diferencias entre las sesiones y las cookies son que las sesiones no se almacenan en ficheros en el disco, sino que se guarda un registro de ellas en el servidor. Cada cliente accede a su propia sesión a través de un identificador único, una clave alfanumérica que se pasan cliente y servidor en las peticiones. Además, podemos almacenar en sesión cualquier información (no sólo textos), y no se pueden desactivar desde el navegador.

Para manejar datos en una sesión, primero deberemos crearla con la función `session_start()`. Esta función crea la sesión si no estaba creada, y en caso de que ya exista, utiliza esa sesión. Es aconsejable poner esta función al principio de todas las páginas que necesiten sesiones.

Después, utilizaremos el array `$_SESSION` para guardar y recuperar datos de la sesión. Por ejemplo, si queremos guardar el login del usuario que nos ha enviado por un formulario, pondríamos algo como:

PHP

``` php
$_SESSION["loginUsuario"] = $_REQUEST["login"];
```

Si queremos eliminar algún dato de la sesión, usaremos la función `unset` con dicho dato del array:

PHP

``` php
unset($_SESSION["loginUsuario"]);
```

Si queremos cerrar la sesión entera (y perder todo lo que haya en el array `$_SESSION`), usamos la función `session_destroy()`. Es aconsejable borrar antes a mano todas las variables que hayamos creado en la sesión, para que no se queden ocupando memoria. Para ello, en lugar de hacer *unset* con cada variable, también podemos hacer:

PHP

``` php
$_SESSION = array();
session_destroy();
```

#### 2.1. Ejemplo

Veamos un ejemplo un poco más completo de todo esto. Imaginemos que queremos guardarnos en sesión el e-mail de un usuario que nos llega a través de un formulario. En la página donde recogemos los datos de ese formulario haríamos algo así:

PHP

``` php
// Esto nos permitirá acceder al array $_SESSION
session_start();

// Comprobamos si llega un e-mail en la petición
if (isset($_REQUEST['email']))
{
    // Almacenamos el e-mail en una casilla del array $_SESSION,
    // con el nombre que queramos (por ejemplo, 'emailUsuario')
    $_SESSION['emailUsuario'] = $_REQUEST['email'];
}

// ... Resto del código de la página
```

En las páginas donde queramos acceder a esta variable (para mostrarla en pantalla, o para enviar un e-mail a ese usuario, por ejemplo), basta con que volvamos a inicializar la sesión y consultemos el valor:

PHP

``` php
session_start();
if (isset($_SESSION['emailUsuario']))
{
    // Hacer lo que queramos con $_SESSION['emailUsuario']
}
else
{
    // Si no existe, podemos redirigir a otra página, por ejemplo
    header("Location:otraPagina.php");
}
```

Finalmente, cuando queramos eliminar estos datos de sesión del usuario, podemos llamar a `session_destroy`. Es conveniente también eliminar una a una las variables, o limpiar el array de sesión para liberar la memoria:

PHP

``` php
session_start();
if (isset($_SESSION['emailUsuario']))
    unset($_SESSION['emailUsuario']);
// También serviría esto:
// $_SESSION = array();
session_destroy();
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **02_carro** con una página llamada **carro.php** con una lista de enlaces de diferentes artículos y su precio. Por ejemplo:

- Zapatillas Nike (60 euros)
- Sudadera Domyos (15 euros)
- Pala de pádel Vairo (50 euros)
- Pelota de baloncesto Molten (20 euros)

Puedes alimentar la lista desde un array de artículos previamente definido en PHP, como este:

PHP

``` php
$articulos = array(
    array("id" => 1, "nombre" => "Zapatillas Nike", "precio" => 60),
    array("id" => 2, "nombre" => "Sudadera Domyos", "precio" => 15),
    array("id" => 3, "nombre" => "Pala de pádel Vairo", "precio" => 50),
    array("id" => 4, "nombre" => "Pelota de baloncesto Molten", "precio" => 20)
);
```

Cada vez que el usuario haga clic en un artículo, se enviará a la propia página, recogerá el código o *id* del artículo (que se le enviará como parámetro) y con ello buscará el artículo en el catálogo y acumulará en sesión el total de lo que ha ido comprando, junto con un listado de los artículos que ha seleccionado, para mostrarlo todo por pantalla. Por ejemplo:

Terminal / Texto

``` php
- Zapatillas Nike (60 euros)
- Pala de pádel Vairo (50 euros)
Total comprado: 110 euros
```

Añade un enlace a la página que sea “Vaciar carro” que limpie el carro y deje así el total a 0.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta **03_login** en la carpeta de ejercicios. Dentro vamos a crear un pequeño sistema de login y uso de sesiones. Crea los siguientes archivos:

- **usuarios.txt** donde vamos a guardar varios logins y passwords de prueba, separados por “:”, uno por fila, como en este ejemplo:

Terminal / Texto

``` php
usu1:pass1
usu2:pass2
prueba:passprueba
```

- **cabecera.inc** que hará lo siguiente:
  - Comprobará si existe en sesión un atributo llamado *loginusu*. Si no existe, redirigirá a la página *login.php* que haremos después. Si existe, sacará un menú de enlaces a las páginas *pag1.php* y *pag2.php* y a *cerrar_sesión* este enlace llama a la propia página cerrando la sesión
  - Crea las páginas **index.php**, **pag1.php** y **pag2.php** que incluyan la cabecera anterior (con *require*), y como contenido, ponles simplemente un mensaje de bienvenida diferente para cada página (para identificarlas).
  - Finalmente, la página de **login.php** tendrá un formulario para pedirle al usuario su login y password, y se llamará a sí misma. Los datos que reciba del formulario, los comparará con los del fichero *usuarios.txt* para ver si coincide con alguno. Si coincide, creará un atributo *loginusu* en sesión con el login del usuario y redirigirá a *index.php*. Si no coincide con ninguno, se volverá a cargar el propio formulario, con un mensaje de error en rojo indicando que el login o la contraseña son incorrectos.

### 3. Cuándo usar cookies o sesiones {#sec06-3}

Ya hemos visto estos dos mecanismos de compartir y actualizar información entre cliente y servidor, pero… ¿cuándo es conveniente utilizar cookies y cuándo sesiones? Básicamente debemos regirnos por estas sencillas reglas:

- Usaremos cookies para almacenar información simple (texto) y no relevante para el funcionamiento de la web (porque los navegadores pueden desactivar las cookies). Por ejemplo, las últimas búsquedas que ha hecho un usuario en una web, o el login del usuario para recordárselo en el formulario la próxima vez que intente loguearse (aunque el login también deberemos almacenarlo en sesiones para recordar quién ha entrado hasta que cierre sesión).
- Usaremos sesiones cuando queramos almacenar datos complejos, o cruciales para el funcionamiento de la web, ya que no pueden ser desactivadas por el navegador. Por ejemplo, el login del usuario (no el password) es útil almacenarlo en sesiones, para tener la certeza de poder identificarlo en cada página que visita (si estuviera en cookies, podrían desactivarse y perder quién ha entrado). Los elementos de un carro de la compra que tengamos añadidos de una tienda virtual, también se deberían almacenar en sesiones, pues son (o pueden ser) datos complejos, no simple texto.
- No usaremos ni una ni otra para almacenar información privada del usuario, como por ejemplo contraseña, número de tarjeta de crédito, etc.

{{< ilustra id="ud06-cookies-sesiones" alt="Con cookies, el dato se guarda en el navegador y viaja en cada petición. Con sesiones, el dato se guarda en el servidor y el navegador solo tiene un identificador." pie="Fíjate en dónde está el dato: en el navegador o en el servidor." >}}

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 8. Comunicación Asíncrona Frontend-Backend (AJAX y JSON) {#t-08}

Tema 7: Peticiones HTTP asíncronas con XMLHttpRequest y Fetch API, serialización {{< g "ajax" "JSON" >}} (json_encode, json_decode) y arquitectura de servicios desacoplados.

**AJAX** son las siglas de *Asynchronous {{< g "javascript" "JavaScript" >}} And XML* (JavaScript asíncrono y XML). Hace referencia a una técnica que permite realizar peticiones desde la parte cliente de una web empleando JavaScript, recibir la información de forma asíncrona (es decir, sin quedarse esperando a recibir la respuesta), recoger los datos recibidos y actualizar con ellos una parte de la página, sin necesidad de recargarla en su totalidad.

Para ello, emitiremos peticiones a un servidor web desde JavaScript, y dejaremos definido un método que se ejecutará cuando se reciba la respuesta. Dentro de ese método, típicamente se recogen los datos recibidos y se muestran en una parte de la página. Veremos a continuación cómo definir cada uno de estos pasos.

### 1. Envío de la petición desde JavaScript {#sec07-1}

Para enviar una petición AJAX desde JavaScript haremos uso de un objeto especial ya predefinido en el lenguaje llamado `XMLHttpRequest`. Debemos inicializarlo, y definir sobre él:

- El recurso del servidor que queremos solicitar, indicando la URL
- Qué función queremos que se ejecute cuando se reciba la respuesta, a través del {{< g "evento" "evento" >}} *onreadystatechange* del propio objeto
- Enviar la petición

{{< ilustra id="ud06-ajax" alt="Sin AJAX, al pulsar un botón el servidor devuelve la página entera y se vuelve a dibujar toda. Con AJAX, el servidor devuelve solo el dato y se cambia una parte de la página." pie="En naranja, lo que se vuelve a dibujar." >}}

Aquí vemos un ejemplo donde llamamos a una página llamada *prueba.php* (alojada en la raíz del servidor donde se encuentra el propio archivo JavaScript). El contenido que se reciba se volcará en el interior del elemento con *id* “contenido”.

{{< g "php" "PHP" >}}

``` php
const xhttp = new XMLHttpRequest();
xhttp.onreadystatechange = function() {
    if (this.readyState == 4 && this.status == 200) {                
        let elemento = document.getElementById("contenido");
        elemento.innerHTML = this.responseText;
    }
}
xhttp.open("GET", "prueba.php", true);
xhttp.send();
```

El método `open` es el que se encarga de definir a qué recurso queremos acceder (*prueba.php*), y su tercer parámetro a *true* indica que queremos llamarlo de forma asíncrona para no detener el código esperando respuesta. Cuando se invoca el método `send` se envía la petición, y cuando se reciba se ejecutará la función del evento *onreadystatechange*. Dentro de este evento, comprobamos si la petición ha finalizado (`readyState == 4`) y además si lo ha hecho correctamente (`this.status == 200`). Si es así, recogemos la respuesta y la mostramos en el elemento seleccionado.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta 07_ajax para los ejercicios de esta {{< g "sesion" "sesión" >}}:

Dentro de esta carpeta, define una carpeta llamada **01_listacompra** con una página llamada **lista_compra.html** que tenga algún encabezado *h1* que diga “Lista de la compra”, y un espacio para cargar una lista no ordenada de elementos. Cuando pulsemos un botón “Cargar lista” llamaremos por AJAX a una página **listado.php**, . de la misma carpeta, que devolverá una lista de la compra leída de un fichero de texto, y transformada a lista no ordenada en HTML. Al recibirla, se mostrará la lista en el lugar habilitado de la página HTML.

### 2. AJAX y JSON[](https://nachoiborraies.github.io/javascript/md/es/03b#2-ajax-y-json) {#sec07-2}

**JSON** son las siglas de *JavaScript Object Notation*, una sintaxis propia de Javascript para poder representar objetos como cadenas de texto, y poder así serializar y enviar información de objetos a través de flujos de datos (archivos de texto, comunicaciones cliente-servidor, etc).

Un objeto JavaScript se define mediante una serie de propiedades y valores. Por ejemplo, los datos de una persona (como nombre y edad) podríamos almacenarlos así:

PHP

``` php
let persona = {
    nombre: "Nacho",
    edad: 39
};
```

Este mismo objeto, convertido a JSON, formaría una cadena de texto con este contenido:

PHP

``` php
{"nombre":"Nacho","edad":39}
```

Del mismo modo, si tenemos una colección (vector) de objetos como ésta:

PHP

``` php
let personas = [
    { nombre: "Nacho", edad: 39},
    { nombre: "Mario", edad: 4},
    { nombre: "Laura", edad: 2},
    { nombre: "Nora", edad: 10}
];
```

Transformada a JSON sigue la misma sintaxis, pero entre corchetes:

PHP

``` php
[{"nombre":"Nacho","edad":39}, {"nombre":"Mario","edad":4},  
 {"nombre":"Laura","edad":2}, {"nombre":"Nora","edad":10}]
```

JavaScript ofrece un par de métodos útiles para convertir datos a formato JSON y viceversa. Estos métodos son `JSON.stringify` (para convertir un objeto o array JavaScript a JSON) y `JSON.parse` (para el proceso inverso, es decir, convertir una cadena JSON en un objeto JavaScript). Aquí vemos un ejemplo de cada uno:

PHP

``` php
let personas = [
    { nombre: "Nacho", edad: 39},
    { nombre: "Mario", edad: 4},
    { nombre: "Laura", edad: 2},
    { nombre: "Nora", edad: 10}
];

// Convertir array a JSON
let personasJSON = JSON.stringify(personas);
console.log(personasJSON);

// Convertir JSON a array
let personas2 = JSON.parse(personasJSON);
console.log(personas2);
```

JSON puede resultar una herramienta realmente útil combinada con AJAX, ya que va a permitir que el servidor envíe información al cliente en formato JSON (sin un formato específico) y que ese mismo cliente adapte la información y le dé el formato adecuado a sus necesidades. De este modo, un servidor puede proporcionar la misma información a distintos clientes (aplicación web, de escritorio, móvil) y que cada una la adapte visualmente a su entorno particular.

El siguiente fragmento de código define un array de datos en PHP y lo envía en formato JSON, usando la función `json_encode` de PHP:

PHP

``` php
$datos = array(
    "nombre" => "Nacho",
    "telefono" => "611223344",
    "edad" => 43
);
echo json_encode($datos);
```

Suponiendo que el código anterior esté en una página llamada *datos.php*, este otro código invoca a esa página desde JavaScript usando AJAX, recoge el resultado JSON, lo convierte a JavaScript y muestra el resultado en una sección identificada como *contenido*:

PHP

``` php
const xhttp = new XMLHttpRequest();
xhttp.onreadystatechange = function() {
    if (this.readyState == 4 && this.status == 200) {                
        let elemento = document.getElementById("contenido");
        let datos = JSON.parse(this.responseText);
        elemento.innerHTML = "<ul>";
        elemento.innerHTML += "<li>Nombre: " + datos.nombre + "</li>";
        elemento.innerHTML += "<li>Teléfono: " + datos.telefono + "</li>";
        elemento.innerHTML += "<li>Edad: " + datos.edad + "</li>";
        elemento.innerHTML += "</ul>";
    }
}
xhttp.open("GET", "datos.php", true);
xhttp.send();
```

[Ver Solución](/ud06-php/ud06-practicas/)

Haz una copia del ejercicio anterior en otra carpeta llamada **02_listacompraJSON** y añade estos cambios:

- El fichero **listado.php** leerá los datos de la compra de un fichero y los enviará al cliente en formato JSON. En este caso enviaremos un array de objetos JavaScript, donde cada uno tendrá un único campo con el título del artículo
- El fichero **lista_compra.html** pedirá el listado por AJAX, como antes, pero ahora lo que recibirá será un array de datos en formato texto, que deberá convertir a JSON y mostrar en el lugar correspondiente de la página.

#### 2.1. Envío de formularios con AJAX[](https://nachoiborraies.github.io/javascript/md/es/03b#21-env%C3%ADo-de-formularios-con-ajax)

También es posible utilizar AJAX para enviar {{< g "formulario" "formularios" >}} de forma asíncrona desde el cliente, recoger la respuesta y mostrarla en un lugar de la página sin tener que recargarla toda. Supongamos que tenemos un formulario identificado con `name="form1"`, y queremos enviar sus datos por AJAX a `procesar_formulario.php`. Dicho formulario puede tener establecidos sus mecanismos de {{< g "validacion" "validación en el cliente" >}}, así que lo que haremos será alterar el comportamiento del evento *submit* para deshacer el comportamiento por defecto y enviar el formulario de otro modo. Para ello, crearemos un objeto de tipo `FormData` de JavaScript, con los datos del formulario, y los enviaremos por AJAX a la página destino, recogiendo la respuesta:

PHP

``` php
let formulario = document.form1;
formulario.addEventListener("submit", function(evento)
{
    evento.preventDefault();
    let datos = new FormData(formulario);
    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function() {
        if (this.readyState == 4 && this.status == 200) {                
            // Recoger respuesta del servidor y procesarla
            let datosRecibidos = JSON.parse(this.responseText);
            // Mostrar los datos en algún componente
            ...
        }
    }
    xhttp.open("POST", "procesar_formulario.php", true);
    xhttp.send(datos);
});
```

[Ver Solución](/ud06-php/ud06-practicas/)

Haz una copia del ejercicio anterior en otra carpeta llamada **03_listacompraJSONForm** y haz que el fichero **lista_compra.html** tenga ahora, además de lo anterior, un formulario para poder dar de alta nuevos títulos de artículos en la lista de la compra. Cuando enviemos el formulario, desde AJAX crearemos un `FormData` con sus datos y lo enviaremos a otra página **nuevo.php**, que lo añadirá al fichero con la lista de la compra, y redirigirá a **listado.php** para que devuelva la lista actualizada en formato JSON. Al recibir la lista JSON (tras enviar el formulario) se actualizará en *lista_compra.html*. De este modo, la lista se actualizará tanto al pulsar el botón de “Cargar lista” como al enviar el formulario.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 9. Programación Orientada a Objetos en PHP (POO) {#t-09}

Tema 8: Clases, propiedades y métodos, constructor \_\_construct, modificadores de visibilidad (public, private, protected), getters/setters y herencia con parent::.

La Programación Orientada a Objetos es una forma de programar relativamente reciente (en {{< g "php" "PHP" >}} existe desde su versión 5), si la comparamos con la forma convencional de programar que hemos visto hasta ahora en los apartados previos, llamada programación estructurada y modular, que utiliza simplemente estructuras de control de flujo (*if*, *while*, *for*) y funciones para estructurar y dividir el código de un programa.

Mediante la Programación Orientada a Objetos, se pretende identificar cada uno de los tipos de objeto que componen un programa. A cada uno de esos tipos se le llama **clase**, y está compuesto por una serie de propiedades o **atributos**, y una serie de operaciones que puede realizar (**métodos**). Cada variable que creemos de ese tipo será un **objeto** de esa clase, con sus propios valores para sus propiedades o atributos.

### 1. Ejemplo sencillo {#sec08-1}

Veámoslo con un ejemplo. Imaginemos que tenemos una base de datos donde queremos almacenar el software que tenemos en casa. De cada software queremos almacenar un código identificativo, su título y su versión. También queremos que, para cualquier software, podamos mostrar sus datos por pantalla.

Para representar cualquier software que queramos gestionar, podemos crearnos una clase llamada `Software`, y definirle los atributos que va a tener (en este caso, su código, título y versión) y las operaciones que va a poder realizar, que definiremos en forma de funciones (por ejemplo, mostrar sus datos). Para hacer esto en PHP, usaremos la palabra `class` con el nombre de la clase que queramos (en este caso, *Software*), y dentro definimos sus atributos (con algún valor predeterminado, si queremos) y sus funciones o métodos.

PHP

``` php
class Software
{
    private $codigo = 0;
    private $titulo = "";
    private $version = "1";

    public function MostrarDatos()
    {
        echo "<p>$this->titulo ($this->version)</p>";
    }
}
```

Una diferencia importante entre los atributos de la clase y las variables normales es que, para poderlos referenciar en cualquier método de la clase, tenemos que anteponerle el objeto `$this`, seguido del operador flecha `->` y el nombre del atributo (sin el dólar). Esto es así para evitar problemas en el caso de que alguna otra variable en la función se llame igual que el atributo.

A diferencia del resto de código PHP, no podemos interrumpir la definición de una clase para intercalar código HTML en medio, toda la clase debe estar comprendida entre el mismo par de etiquetas `<?php` y `?>`. Las palabras `private` y `public` las explicaremos más adelante.

### 2. Creación de objetos {#sec08-2}

Ya tenemos la clase creada. ¿Cómo usamos variables de tipo *Software*? Para poder crear variables u objetos de cualquier clase, necesitamos definir una función especial llamada **constructor**. Estas funciones pueden recibir una serie de parámetros, que normalmente son los valores que queremos asignarles a los distintos atributos. Así, por ejemplo, para nuestra clase anterior, podemos definir un constructor que reciba tres parámetros (uno para el código, otro para el título y otro para la versión) y los asigne a los correspondientes atributos:

PHP

``` php
class Software
{
    private $codigo = 0;
    private $titulo = "";
    private $version = "1";

    public function __construct($c, $t, $v)
    {
        $this->codigo = $c;
        $this->titulo = $t;
        $this->version = $v;
    }

    ...
}
```

Con esto, ya podemos crear variables de este tipo, usando el operador `new` para crear cada objeto. Por ejemplo, así crearíamos dos variables de tipo Software, `$s1` y `$s2`, con diferentes datos cada una (desde fuera de la clase, si queremos):

PHP

``` php
$s1 = new Software(1, "LibreOffice", "6.0");
$s2 = new Software(2, "GIMP", "3.8");
```

Y para llamar a las funciones de la clase y poder, por ejemplo, mostrar los datos de cada software por pantalla, haríamos algo como esto.

PHP

``` php
echo "<p>Datos del primer programa:</p>";
$s1->MostrarDatos();
echo "<p>Datos del segundo programa:</p>";
$s2->MostrarDatos();
```

Observa que usamos el operador `->` para llamar a la función de un objeto. Ya hemos visto algo parecido anteriormente para acceder al error de una excepción.

### 3. Modificadores de acceso {#sec08-3}

Cuando hemos creado la clase *Software*, delante de los atributos o propiedades de la clase hemos puesto la palabra *private*, que es un modificador de acceso que quiere decir que no se puede acceder a esos atributos desde fuera de la clase (para preservar que su valor no se modifique sin control). En cambio, las funciones tienen el modificador *public*, para poderlas llamar desde fuera.

En general, podemos utilizar tres modificadores diferentes en las clases:

- **private**: el elemento no puede ser visto desde fuera de la clase
- **public**: el elemento puede verse y utilizarse fuera de la clase. Es el modificador por defecto si no indicamos uno nosotros
- **protected**: para herencia, el elemento es visible desde la propia clase o las clases heredadas; veremos el tema de la herencia a continuación.

#### 3.1. Getters y setters

Hemos dicho que los atributos de una clase normalmente son privados. Esto es así para no poder acceder a ellos directamente desde fuera, y cambiar su valor erróneamente. Por ejemplo, en el caso anterior, si los atributos fueran públicos, alguien podría intentar acceder al código de un programa y darle un valor negativo:

PHP

``` php
$s1 = new Software(...);
...
$s1->codigo = -1;
```

Para evitar esto, se suelen dejar privados, y para acceder a su valor o modificarlo, se añaden unas funciones o métodos especiales, llamadas comúnmente **getters y setters**. Los primeros (*getters*) se llaman así porque el nombre de la función suele empezar por `__get` y sirven para obtener el valor del atributo al que representan. Los segundos (*setters*) se llaman así porque la función suele empezar por `__set` y se emplean para modificar el valor del atributo. Dentro de esta segunda función, podemos hacer alguna comprobación previa antes de cambiar el valor del atributo (por ejemplo, en el caso del código, comprobar que no tenga un valor negativo).

PHP

``` php
class Software
{
    private $codigo;
    private $titulo;
    private $version;
    ...

    public function __get($nombre)
    {
        if ($nombre == 'Cod')
            return $this->codigo;
        else if ($nombre == 'Titulo')
            return $this->titulo;
        else if ($nombre == 'Version')
            return $this->version;
    }

    public function __set($nombre, $valor)
    {
        if ($nombre == 'Cod' && $valor > 0)
            $this->codigo = $valor;
        else if ($nombre == 'Titulo')
            $this->titulo = $valor;
        else if ($nombre == 'Version')
            $this->version = $valor;
    }
    ...
}
```

Observa que el método `__get` recibe como parámetro un nombre (el que queramos), y luego dentro de la función emparejamos cada nombre con el atributo al que queramos enlazarlo. Si ponemos *Cod*, lo asociaremos al atributo `$codigo`, y así sucesivamente.

Con esto, si queremos cambiar el código del objeto anterior, podríamos hacerlo con su setter correspondiente, y asegurarnos de que se cambiará a un valor correcto.

PHP

``` php
$s1->Cod = -1; // Esto no hará nada
$s1->Cod = 10; // Esto sí funcionará
```

La llamada al *setter* o al *getter* no es como en el resto de funciones. Tenemos que poner el nombre del objeto, el operador `->` y un nombre (de entre los que vaya a aceptar el *getter* o *setter*), y en el caso de querer asignarle un valor, se lo asignamos como si fuera una variable normal. Ese nombre, como podemos apreciar, no tiene por qué coincidir con el nombre del atributo. Dentro de la función nos encargamos de emparejar cada nombre con el atributo, así que pueden ser diferentes, ya que la asociación la hacemos nosotros a mano.

### 4. Herencia {#sec08-4}

La herencia es una de las herramientas más potentes de la programación orientada a objetos. Consiste en definir una clase partiendo de otra, y suponiendo que la nueva clase es un subtipo de la anterior. Por ejemplo, si tuviéramos una clase *Animal* con una serie de atributos comunes de cualquier animal (por ejemplo, color y número de patas), podríamos definir una clase *Perro* que heredara de *Animal*, con lo que ya tendría implícitamente todo lo que tuviera *Animal* (en este caso, los atributos del color y número de patas), y además, podríamos añadir a esta nueva clase las características propias de un perro (por ejemplo, el tipo de ladrido).

Volviendo a nuestro ejemplo del *Software*, imaginemos que, entre el software que tenemos en casa, tenemos varios videojuegos, y que de ellos nos interesa guardar, además del título y la versión, la plataforma para la que están hechos (PC, consola, etc.). En este caso, como los videojuegos son un subtipo de software, podemos aplicar herencia, y crear una nueva clase `Videojuego` que herede de *Software*, así:

PHP

``` php
class Videojuego extends Software
{
    private $plataforma;

    public function __construct($c, $t, $v, $p)
    {
        $this->codigo = $c;
        $this->titulo = $t;
        $this->version = $v;
        $this->plataforma = $p;
    }

    ...
}
```

A la clase heredada (en este caso, *Software*), se le suele llamar clase base, superclase o clase padre. A la clase que hereda, se le llama subclase, clase derivada o clase hija.

Así, la clase *Videojuego* heredará todo lo que tenemos hecho en *Software*. Recuerda que los modificadores *private* impiden que el elemento que lo tiene sea visible desde fuera. Eso quiere decir que, ahora mismo, en *Videojuego*, no podríamos acceder directamente a los atributos `$codigo`, `$titulo` o `$version`, pero sí podemos acceder a los *getters* y *setters* de *Software* para darles valor o consultarlo. De todas formas, si quisiéramos acceder directamente a esos atributos, sin pasar por los *getters* y *setters*, tendríamos que definirlos como *protected* en la clase *Software*.

PHP

``` php
class Software
{
    protected $codigo;
    protected $titulo;
    protected $version;

    ...
}
```

Así, el constructor que hemos definido antes en *Videojuego* sí funcionaría (antes no, porque los atributos eran private).

#### 4.1. El elemento parent

Hemos visto que el objeto `$this` nos sirve para referenciar a los atributos o elementos de una clase, y poderlos distinguir de otros externos que se llamen igual. Del mismo modo, podemos referenciar a los atributos o métodos de la clase padre mediante el objeto `parent`, con la sintaxis `parent::metodo(...)`. Así, por ejemplo, en el caso anterior, no sería necesario duplicar el código en el constructor de la clase hija para los atributos que asigna la clase padre. Podríamos poner:

PHP

``` php
public function __construct($c, $t, $v, $p)
{
    parent::__construct($c, $t, $v);
    $this->plataforma = $p;
}
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta **08_poo** para los ejercicios de esta {{< g "sesion" "sesión" >}}. Dentro crea una página llamada **clases.php** con una clase llamada **Persona** que tenga como atributos un DNI, un nombre y un email. Crea un constructor que permita rellenar esos tres atributos, y los *getters* y *setters* correspondientes. Define también un método *Mostrar* para sacar por la página los datos de la persona (en un párrafo, separados por guiones). Define adecuadamente la visibilidad (pública o privada) de cada atributo o método.

Crea una segunda clase llamada **Estudiante** que herede de *Persona*, y añada un atributo llamado *numExpediente*. Crea su constructor, sus *getters* y *setters* y su correspondiente método *Mostrar*.

Fuera de las clases, entre el código HTML de la página, crea un objeto de cada tipo (una *Persona* y un *Estudiante*), con los valores que quieras, llama después a algún setter de cada una para cambiar el valor de algún atributo, y finalmente llama a sus métodos *Mostrar* para que saquen la información de cada uno.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

## 10. Acceso a Bases de Datos Relacionales con PDO {#t-10}

Tema 9: Conexión segura con {{< g "pdo" "PDO" >}} a MySQL/MariaDB, sentencias preparadas contra SQL Injection, consultas SELECT (fetch/fetchAll), operaciones INSERT/UPDATE/DELETE y transacciones.

Existen diferentes alternativas para conectar y acceder a bases de datos desde {{< g "php" "PHP" >}}. El propio lenguaje ya incorpora una serie de funciones específicas que permiten conectar y utilizar directamente distintos SGBD conocidos, como MySQL o PostgreSQL. Sin embargo, en esta sección vamos a aprender a gestionar bases de datos utilizando **PDO** (*PHP Data Objects*), una capa de acceso a bases de datos independiente del SGBD que se vaya a utilizar. De este modo, el código que vamos a definir para conectar, consultar, insertar, etc, va a servirnos para cualquier servidor de base de datos que utilicemos, cambiando únicamente los datos de la conexión.

### 1. Preparación de la base de datos {#sec09-1}

Antes de conectar con una base de datos, evidentemente tenemos que tenerla creada y lista. Si utilizamos XAMPP, este paso puede hacerse fácilmente a través de la herramienta **phpMyAdmin** que ya viene instalada. Para usarla, accedemos a su URL predeterminada, que suele ser *http://localhost/phpmyadmin*.

> [!NOTE]
> : en el *manager* de XAMPP, tendremos que tener en marcha tanto el servidor Apache como el servidor MySQL para poder conectar con *phpMyAdmin*.

<figure>
<figure>
<img src="../../php/archivos/img/03_phpmyadmin.png" alt="03_phpmyadmin.png" />
</figure>
</figure>

En el panel izquierdo tenemos un enlace *Nueva* para crear bases de datos, y debajo de este enlace, un listado con las bases de datos actuales para poder acceder a cualquiera de ellas.

Para crear una base de datos, simplemente indicamos su nombre y su sistema de codificación (típicamente UTF8):

<figure>
<figure>
<img src="../../php/archivos/img/03_phpmyadmin2.png" alt="03_phpmyadmin2.png" />
</figure>
</figure>

Después, ya podemos crear tabla(s) en la base de datos, indicando cuántas columnas necesitamos (aunque luego podemos añadir más, o quitar):

<figure>
<figure>
<img src="../../php/archivos/img/03_phpmyadmin3.png" alt="03_phpmyadmin3.png" />
</figure>
</figure>

El siguiente paso será definir el nombre, tipo de datos y restricciones de cada campo de la tabla:

<figure>
<figure>
<img src="../../php/archivos/img/03_phpmyadmin4.png" alt="03_phpmyadmin4.png" />
</figure>
</figure>

Con esto, ya tendremos la tabla creada en la base de datos. Haciendo clic en ella desde el panel principal podremos consultar la información que haya guardada en cada momento.

Además, desde las opciones del menú superior *Importar* y *Exportar* podemos incorporar nuevas bases de datos (previamente exportadas) o exportar el contenido de las existentes para hacer copias de seguridad o llevarlas a otro servidor.

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una base de datos llamada *videojuegos* con una tabla *videojuegos* como la del ejemplo anterior, usando *phpMyAdmin*.

### 2. Configuración de la conexión {#sec09-2}

A la hora de conectar con cualquier base de datos, tenemos que tener en cuenta cuatro o cinco parámetros clave:

- Dirección del servidor de bases de datos. Típicamente suele estar alojado en la misma máquina donde tenemos el servidor web Apache, así que esta dirección suele ser *localhost*.
- Puerto de conexión con el servidor. Normalmente cada servidor queda escuchando por su puerto por defecto y no es necesario configurarlo. Así, el puerto por defecto de MySQL es el 3306, por ejemplo.
- Nombre de la base de datos a la que queremos conectar.
- Login y password del usuario con el que queremos conectar. En el caso de XAMPP, por defecto se crea un usuario *root* con contraseña vacía.

Teniendo todo esto en cuenta, el siguiente código nos va a permitir conectar con una base de datos como la que hemos creado en el paso anterior:

PHP

``` php
$host = "localhost";
$nombreBD = "videojuegos";
$usuario = "root";
$password = "";

$pdo = new PDO("mysql:host=$host;dbname=$nombreBD;charset=utf8",
    $usuario, $password);
```

El objeto *PDO* anterior se construye usando tres parámetros:

- URL de conexión, donde indicamos el tipo de base de datos que vamos a usar (MySQL, en este caso), dirección del servidor, nombre de la base de datos y codificación. Notar que simplemente cambiando el tipo de base de datos (PostgreSQL, Oracle…) esta misma línea nos va a servir para conectar con distintos SGBD.
- Usuario y contraseña de acceso

> [!NOTE]
> : estas líneas de conexión van a resultar muy frecuentes en nuestras aplicaciones si accedemos a la base de datos desde distintas páginas PHP, por lo que convendría definirlas en un archivo *.inc* e incluirlo en las páginas que necesiten esa conexión.

### 3. Ejecución de instrucciones SQL {#sec09-3}

Para ejecutar instrucciones SQL, seguiremos dos pasos:

1.  Preparamos la instrucción SQL a ejecutar (SELECT, INSERT, UPDATE, DELETE…). Utilizaremos la instrucción `prepare` para ello.
2.  La ejecutamos, indicando si es necesario algunos parámetros variables en la operación (valores para algunas condiciones o campos). Emplearemos la instrucción `execute` para esta ejecución.

Así lanzaríamos una instrucción INSERT para insertar datos fijos en nuestra tabla *videojuegos* del ejemplo anterior, una vez obtenida la conexión en el objeto `$pdo` anterior.

PHP

``` php
$insercion = $pdo->prepare("INSERT INTO videojuegos(titulo, genero, precio)" .
    " VALUES('Fifa 2020', 'Deportes', 40.95)");
$insercion->execute();
```

{{< ilustra id="ud06-pdo" alt="Si el texto del usuario se pega dentro de la consulta, puede cambiarla y devolver todas las filas. Con una consulta preparada, el texto viaja aparte y se trata siempre como un dato." pie="Con prepare y execute, lo que escribe el usuario nunca se convierte en parte de la orden." >}}

#### 3.1. Parametrizar operaciones

Lo normal es que no hagamos operaciones con todos los datos fijos, sino que parte de la *query* dependa de ciertos parámetros externos (datos que nos llegan de un {{< g "formulario" "formulario" >}}, por ejemplo). En este caso, se prepara la instrucción dejando ciertas partes variables, y luego se le asigna un valor a cada parte con la instrucción `bindParam`:

PHP

``` php
$insercion = $pdo->prepare("INSERT INTO videojuegos(titulo, genero, precio)" .
    " VALUES(:titulo, :genero, :precio)");
$insercion->bindParam(':titulo', $_REQUEST['titulo']);
$insercion->bindParam(':genero', $_REQUEST['genero']);
$insercion->bindParam(':precio', $_REQUEST['precio']);
$insercion->execute();
```

Notar que etiquetamos las partes variables anteponiendo `:` delante de cada una, y luego usamos una instrucción `bindParam` para asignar un valor a cada parámetro (en este caso, con datos supuestamente recogidos de un envío de formulario).

#### 3.2. Resultado de las operaciones

En el caso de operaciones de actualización (inserciones, borrados o modificaciones), el resultado que podemos obtener tras la llamada a `execute` nos proporcionará información sobre si se ha podido realizar correctamente o no la operación, a través de un booleano. Así podríamos saber si la inserción anterior ha sido exitosa:

PHP

``` php
if ($insercion->execute())
{
    // OK
}
else
{
    // Error
}
```

Además, en el caso de las inserciones nos puede venir bien obtener el *id* automático del nuevo registro generado. Para ello podemos utilizar el método `lastInserId` del objeto `$pdo`, tras ejecutar la inserción:

PHP

``` php
$insercion->execute();
$nuevoID = $pdo->lastInserId();
```

Para las consultas (*SELECT*), lo que obtendremos es un array con los registros que cumplen las condiciones para entrar en el listado, con sus datos. Podemos recorrer uno a uno estos registros usando la instrucción `fetch`, y luego acceder a cada campo de cada registro usando un array asociativo (con el nombre de cada campo en la base de datos). Aquí vemos un ejemplo:

PHP

``` php
$consulta = $pdo->prepare("SELECT * FROM videojuegos WHERE genero=:genero");
$consulta->bindParam(':genero', $_REQUEST['genero']);
$consulta->execute();
while($registro = $consulta->fetch())
{
    echo $registro['titulo'];
}
```

### 4. Liberar las conexiones {#sec09-4}

Una vez hemos terminado de trabajar con la base de datos (en cada página donde lo hayamos hecho), para liberar la conexión y que la pueda utilizar otro cliente que quiera acceder, debemos anular (asignar a *NULL*) tanto el objeto de la conexión (`$pdo` en los ejemplos anteriores) como el que hemos utilizado para realizar la operación (variables `$insercion` o `$consulta` en los ejemplos anteriores). Por ejemplo:

PHP

``` php
$consulta = NULL;
$pdo = NULL;
```

[Ver Solución](/ud06-php/ud06-practicas/)

Crea una carpeta llamada **02_videojuegos** en tu espacio de trabajo XAMPP. Define dentro una página llamada **form_videojuego.php** que simplemente tenga un formulario para dar de alta un videojuego en la base de datos (con los campos del título, género y precio, siendo el género un desplegable con varias opciones predefinidas). El formulario se enviará a **insertar_videojuego.php**, que realizará la inserción recogiendo los datos del formulario. Si todo ha ido bien, redirigirá a **index.php**, que mostrará un listado de videojuegos actualizado. Si algo ha ido mal, redirigirá a **error.php** con el mensaje *Error insertando videojuego*.

[Ver Solución](/ud06-php/ud06-practicas/)

Copia la carpeta anterior a otra que se llame **03_videojuegos** y modifica el archivo **index.php** del ejercicio anterior para añadir un formulario de búsqueda que permita filtrar videojuegos por precio. Si especificamos un precio, se mostrarán sólo los videojuegos que sean más baratos que el precio indicado.

##### En este tema

##### Recursos del Tema

[Soluciones de ejercicios](/ud06-php/ud06-practicas/#p-11) [Base de datos (SQL)](https://lorenalresusta.github.io/LM/php/material/ficheros/academia.sql) [Manual MySQL (PDF)](https://lorenalresusta.github.io/LM/php/material/php_jaumeII/35-php-mysql.pdf)

> [!CAUTION]
> **Nunca unas lo que escribe el usuario a una consulta SQL.** Usa `prepare()` y `execute()` con parámetros. Es la defensa contra la inyección SQL.

{{< practicaen "ud06-php/ud06-practicas#p-11" >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego de la UD6](/ud06-php/ud06-juego/): quiz, parejas y caza de errores.
