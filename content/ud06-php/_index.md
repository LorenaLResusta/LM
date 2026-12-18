+++
title = "UD6. PHP"
weight = 6
aliases = ["/php/index.html"]
+++

Aprende a construir aplicaciones web dinámicas en el lado del servidor. Domina la sintaxis moderna de {{< g "php" "PHP" >}} 8+, la gestión de peticiones HTTP, el procesamiento de {{< g "formulario" "formularios" >}}, el control de {{< g "sesion" "sesiones" >}} y cookies, la comunicación asíncrona mediante {{< g "ajax" "AJAX" >}} y la conexión segura a bases de datos MySQL mediante {{< g "pdo" "PDO" >}}.

[Comenzar con el Tema 0](../ud06-php/teoria/01-primeros-pasos-con-php-y-entorno-de-servidor/) [Solucionario (40 Ejercicios)](../ud06-php/practicas/11-solucionario-de-ejercicios-practicos-de-php/) [Descargar BD (SQL)](../php/material/ficheros/academia.sql)

##### Arquitectura Servidor

Apache • MySQL / MariaDB • PDO • PHP 8.x

###### Sintaxis y Lógica Web

Variables, estructuras de control, bucles, modularidad con funciones y tratamiento avanzado de arrays.

###### Seguridad y Sesiones

Saneado anti-XSS con htmlspecialchars, persistencia con cookies y autenticación con \$\_SESSION.

###### BBDD Relacionales con PDO

Consultas preparadas, prevención de inyecciones SQL (SQLi) y operaciones CRUD completas en MySQL.

## Unidades Temáticas del Módulo

##### Primeros pasos con PHP

Introducción a la arquitectura cliente-servidor, instalación del paquete XAMPP (Apache y MySQL) y primera página con phpinfo().

[Abrir Tema 00](../ud06-php/teoria/01-primeros-pasos-con-php-y-entorno-de-servidor/)

##### Elementos básicos del lenguaje

Sintaxis fundamental, delimitadores PHP, variables, constantes, operadores aritméticos, bifurcaciones condicionales y bucles.

[Abrir Tema 01](../ud06-php/teoria/02-elementos-basicos-del-lenguaje-php/)

##### Uso de funciones

Definición de funciones, paso de argumentos por referencia (&), valores por defecto, manipulación de cadenas, fechas y ficheros.

[Abrir Tema 02](../ud06-php/teoria/03-uso-y-definicion-de-funciones-en-php/)

##### Arrays, errores y excepciones

Arrays indexados y asociativos, matrices bidimensionales, bucles foreach y tratamiento robusto de errores mediante try..catch.

[Abrir Tema 03](../ud06-php/teoria/04-arrays-manejo-de-errores-y-ambito-en-php/)

##### Recogida de datos de formularios

Procesamiento de peticiones GET y POST, validación de campos, saneado anti-XSS, checkboxes múltiples y subida de archivos \$\_FILES.

[Abrir Tema 04](../ud06-php/teoria/05-procesamiento-de-formularios-web-con-php/)

##### Redirecciones e inclusiones

Envío de cabeceras HTTP mediante header('Location: ...'), diseño modular de plantillas web con fragmentos include y require.

[Abrir Tema 05](../ud06-php/teoria/06-redirecciones-http-e-inclusiones-modulares/)

##### Cookies y sesiones

Persistencia de estado en el cliente con setcookie(), carritos de compra y autenticación de usuarios segura con \$\_SESSION.

[Abrir Tema 06](../ud06-php/teoria/07-persistencia-de-estado-cookies-y-sesiones-en-php/)

##### Comunicación asíncrona (AJAX)

Intercambio de datos entre {{< g "javascript" "JavaScript" >}} y PHP sin recarga, serialización con json_encode(), fetch API y actualización del {{< g "dom" "DOM" >}}.

[Abrir Tema 07](../ud06-php/teoria/08-comunicacion-asincrona-frontend-backend-ajax-y-jso/)

##### Programación Orientada a Objetos

Clases, visibilidad (public, private, protected), constructor \_\_construct(), métodos accesores getters/setters y herencia.

[Abrir Tema 08](../ud06-php/teoria/09-programacion-orientada-a-objetos-en-php-poo/)

##### Bases de datos con PDO

Conexión a MySQL con PDO, configuración de excepciones, consultas preparadas anti-inyección SQL y operaciones CRUD.

[Abrir Tema 09](../ud06-php/teoria/10-acceso-a-bases-de-datos-relacionales-con-pdo/)

##### 10. Solucionario Completo

Resolución paso a paso de los 40 ejercicios prácticos del temario: código fuente ejecutable, filtrado dinámico y enlaces directos a teoría.

[Ver Solucionario](../ud06-php/practicas/11-solucionario-de-ejercicios-practicos-de-php/)

##### Recursos de Descarga y Base de Datos

[Base de datos Academia (SQL) Script de creación de tablas e inserciones](../php/material/ficheros/academia.sql) [Guía PHP & MySQL (PDF) Manual de referencia adicional (Jaume II)](../php/material/php_jaumeII/35-php-mysql.pdf) [Soluciones AJAX (ZIP) Archivos fuente empaquetados](../php/material/ejercicios/07_Ajax_comunicacion_asincrona_soluciones.zip)

## Apartados de la unidad

{{% pages display="tree" %}}
