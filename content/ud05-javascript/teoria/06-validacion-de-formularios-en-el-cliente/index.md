+++
title = "6. Validación de Formularios en el Cliente"
weight = 6
aliases = ["/javascript/archivos/06_formularios.html"]
+++

Control de integridad de datos en el navegador antes del envío al servidor: acceso a controles mediante nombres o ID, comprobación de campos de texto, casillas de verificación (checkbox), grupos de radio y listas desplegables (select), expresiones regulares avanzadas (RegEx), interceptación de envíos con preventDefault, la API nativa Constraint Validation de {{< g "html5" "HTML5" >}} (setCustomValidity, validity object) y feedback visual con pseudo-clases {{< g "css" "CSS" >}} y {{< g "bootstrap" "Bootstrap" >}} 5.

## Validación Tradicional en el Cliente {#sec6-1}

Una de las razones históricas fundamentales que motivaron la creación de {{< g "javascript" "JavaScript" >}} fue la necesidad de **validar la información de los {{< g "formulario" "formularios" >}} directamente en el navegador** antes de enviarla a través de la red al servidor.

Al validar en el cliente evitamos enviar peticiones erróneas que sobrecarguen el backend, ahorramos ancho de banda y ofrecemos una respuesta instantánea al usuario sin recargar la página.

> **Nota: Regla de oro de seguridad web**
>
> La {{< g "validacion" "validación en el cliente" >}} con JavaScript y HTML5 está orientada a la *experiencia de usuario (UX)*. Sin embargo, un usuario malintencionado puede saltársela fácilmente desactivando JavaScript o enviando peticiones directas vía cURL/Postman. Por tanto, **todo dato debe ser revalidado obligatoriamente en el servidor (backend)** antes de guardarlo en base de datos.

## Acceso a los Datos del Formulario {#sec6-1-1}

Existen dos formas estándar de acceder a los controles de un formulario desde JavaScript:

###### 1. Mediante atributos name

Acceso directo a través de la jerarquía de propiedades del objeto `document`:

``` javascript
let f = document.miFormulario;
let inputEmail = f.email;
```

###### 2. Mediante getElementById o querySelector

Acceso unificado por identificador único del elemento en el {{< g "dom" "DOM" >}}:

``` javascript
let inputEmail = document.getElementById("email");
// O bien: document.querySelector("#email");
```

## Consulta y Comprobación de Valores según el Tipo de Control {#sec6-1-2}

Cada elemento interactivo presenta peculiaridades para leer su estado:

###### Campos de Texto (text, email, password, textarea)

Se consulta la propiedad `.value` (cadena de texto) para verificar si está vacía o nula:

``` javascript
let campo = document.miForm.login;
if (campo.value.trim() === "") {
    alert("El login es obligatorio.");
}
```

###### Casillas Checkbox y Botones de Radio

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

###### Listas Desplegables (\<select\>)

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

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t6_01_form_js.html) [Ver Código Resuelto](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_1)

## Validación de Patrones con Expresiones Regulares (RegEx) {#sec6-1-3}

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

## Interceptación del Envío Global (Evento submit) {#sec6-1-4}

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

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t6_02_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_2)

## Validación Nativa HTML5 y Constraint Validation API {#sec6-2}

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

[Probar Solución](../../javascript/material/ejercicios/aprendizaje/t6_03_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_3)

## Estilos CSS y Clases Nativas de Bootstrap 5 {#sec6-2-3}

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

> **Consejo: Contenedores de feedback de Bootstrap**
>
> Junto a cada control podemos situar `<div class="invalid-feedback">Mensaje de error claro</div>` para una experiencia visual limpia, accesible y ergonómica.

## Boletín Oficial de Ejercicios del Tema 6 {#sec-ejercicios}

[Catálogo Global](../../ud05-javascript/practicas/07-ejercicios-practicos-de-javascript/)

Colección oficial de ejercicios prácticos de validación de formularios:

Ejercicio 6.1

Acceso a todos los controles básicos de formulario: input de texto, numérico, checkbox, grupo de radio buttons y lista select.

[Probar](../../javascript/material/ejercicios/aprendizaje/t6_01_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_1) Ejercicio 6.2

Interceptación de envío con el evento `submit` y cancelación controlada mediante `e.preventDefault()` ante datos incompletos.

[Probar](../../javascript/material/ejercicios/aprendizaje/t6_02_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_2) Ejercicio 6.3

Integración con HTML5 y Constraint Validation: validación de contraseñas dobles y mensajes custom con `setCustomValidity()`.

[Probar](../../javascript/material/ejercicios/aprendizaje/t6_03_form_js.html) [Solución](../../ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript/#ej_6_3)

###### En esta página

[Ver PDF Original](../../javascript/material/t6_formularios.pdf)

{{< practicaen "ud05-javascript/practicas/07-ejercicios-practicos-de-javascript" "ud05-javascript/practicas/08-ejercicios-resueltos-de-javascript" >}}
