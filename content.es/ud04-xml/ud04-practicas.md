---
title: "UD4 · Prácticas"
weight: 2
bookToc: true
aliases: ["/xml/tema03_xml_xpath_ejercicios_tema7_xpath_13.html"]
---

# UD4 · XML

Cada bloque empieza con lo más sencillo. Intenta resolver el ejercicio antes de abrir la solución: equivocarte y corregirlo es lo que hace que se te quede.

## 1. Escribir documentos XML {#p-01}

{{< repasa "ud04-xml/ud04-teoria#t-00" >}}

### 1.1 Encuentra los errores {#p-01-1}

Este documento **no está bien formado**. Tiene cinco errores. ¿Los ves todos sin ayuda del ordenador?

```text
<?xml version="1.0" encoding="UTF-8"?>
<oferta>
  <Vehiculo id=1>
    <marca>Seat & Cupra</marca>
    <precio oferta>10000</precio oferta>
    <extra><nombre>Climatizador</extra></nombre>
  </vehiculo>
</oferta>
```

{{% details title="Solución" %}}

1. `id=1` no lleva comillas. Es `id="1"`.
2. El `&` suelto. Es `Seat &amp; Cupra`.
3. `<precio oferta>` tiene un espacio en el nombre. Es `<precio_oferta>`.
4. `<nombre>` y `<extra>` se cruzan. Hay que cerrar antes `</nombre>`.
5. Se abre `<Vehiculo>` y se cierra `</vehiculo>`. Las mayúsculas cuentan.

{{% /details %}}

### 1.2 Concesionario de coches {#p-01-2}

Un concesionario envía cada semana sus ofertas a un portal de compraventa. De cada vehículo hay que guardar marca, modelo y color, motor y combustible, matrícula, kilómetros, precio original, precio de oferta, extras con su valor y fotos. Puede haber varios extras y varias fotos.

Escribe el documento con **dos vehículos** y ábrelo en el navegador para comprobar que está bien formado.

{{% details title="Pista" %}}
¿Qué datos solo matizan a otro? El color acompaña al modelo, el combustible al motor y el valor al extra. Son buenos candidatos a atributo.
{{% /details %}}

{{% details title="Una solución posible" %}}

```xml
<?xml version="1.0" encoding="UTF-8"?>
<oferta>
  <vehiculo>
    <marca>Ford</marca>
    <modelo color="gris">Focus</modelo>
    <motor combustible="gasolina">Duratec 1.4</motor>
    <matricula>1234BBB</matricula>
    <kilometros>12500</kilometros>
    <precio_inicial>12000</precio_inicial>
    <precio_oferta>10000</precio_oferta>
    <extra valor="250">Pintura metalizada</extra>
    <extra valor="300">Llantas</extra>
    <foto>11325.jpg</foto>
    <foto>11326.jpg</foto>
  </vehiculo>
  <vehiculo>
    <marca>Ford</marca>
    <modelo color="gris">Focus</modelo>
    <motor combustible="diesel">Duratorq 2.0</motor>
    <matricula>1235BBB</matricula>
    <kilometros>125000</kilometros>
    <precio_inicial>10000</precio_inicial>
    <precio_oferta>9000</precio_oferta>
    <extra valor="500">Climatizador</extra>
    <foto>11327.jpg</foto>
  </vehiculo>
</oferta>
```

{{% /details %}}

### 1.3 Buscador de libros {#p-01-3}

Una web muestra libros sobre XML de varias librerías. Diseña el documento con **dos librerías** y al menos **dos libros en cada una**. De cada libro se guarda el ISBN, el nivel (básico, intermedio o avanzado), el título, uno o varios autores, la editorial, el año, la web si la tiene y el precio con su moneda.

| Librería | Título | Autores | Editorial | Año | Precio |
|---|---|---|---|---|---|
| Casa del Libro | XML práctico | Thierry Boulanger | ENI | 2009 | 26.95 € |
| Casa del Libro | Desarrollo de aplicaciones web dinámicas XML y Java | David Parsons | Anaya | 2009 | 52.70 € |
| Amazon | Beginning XML, 4th Edition | David Hunter, Jeff Rafter, Joe Fawcett y otros | Wiley | 2007 | 26.39 $ |
| Amazon | Learning XML, Second Edition | Erik Ray | O'Reilly | 2003 | 21.50 $ |

{{% details title="Una solución posible (un libro)" %}}

```xml
<?xml version="1.0" encoding="UTF-8"?>
<librerias>
  <libreria nombre="Amazon" web="www.amazon.com">
    <libro isbn="ISBN9780470114872" nivel="avanzado">
      <titulo>Beginning XML, 4th Edition</titulo>
      <autores>
        <autor>David Hunter</autor>
        <autor>Jeff Rafter</autor>
        <autor>Joe Fawcett</autor>
      </autores>
      <editorial>Wiley</editorial>
      <anyo>2007</anyo>
      <precio moneda="USD">26.39</precio>
    </libro>
  </libreria>
</librerias>
```

Los autores son elementos porque **se repiten**. Un atributo no puede aparecer dos veces.

{{% /details %}}

### 1.4 Tu música {#p-01-4}

Guarda en XML dos discos que te gusten: título, artista, año, discográfica, género y la lista de canciones con su número y su duración. Decide qué es elemento y qué es atributo y **explica en un comentario por qué**.

### 1.5 El banco {#p-01-5}

Este es el ejercicio más difícil del bloque, porque hay datos relacionados entre sí:

- El banco tiene sucursales, cada una con su código.
- Cada sucursal tiene cuentas corrientes, también con código.
- Una cuenta tiene uno o varios clientes, y cada cliente puede tener **permisos distintos** en cada cuenta.
- Un cliente se identifica por su NIF y puede tener varias cuentas.
- Una cuenta puede tener domiciliaciones.
- Un cliente puede tener préstamos, que son suyos y no de una cuenta.

{{% details title="Pista" %}}
Si escribes los datos del cliente dentro de cada cuenta, los repetirás. Haz una lista de clientes aparte y, en la cuenta, apunta solo su identificador y sus permisos.
{{% /details %}}

{{% details title="Una solución posible, con su DTD" %}}

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE banco [
  <!ELEMENT banco (clientes, sucursales)>
  <!ELEMENT clientes (cliente+)>
  <!ELEMENT cliente (nombre, prestamo*)>
  <!ATTLIST cliente nif ID #REQUIRED>
  <!ELEMENT nombre (#PCDATA)>
  <!ELEMENT prestamo (#PCDATA)>
  <!ELEMENT sucursales (sucursal+)>
  <!ELEMENT sucursal (cuenta*)>
  <!ATTLIST sucursal codigo ID #REQUIRED>
  <!ELEMENT cuenta (titular+, domiciliacion*)>
  <!ATTLIST cuenta codigo ID #REQUIRED>
  <!ELEMENT titular EMPTY>
  <!ATTLIST titular cliente IDREF #REQUIRED
                    permisos (consultar|operar|todo) "consultar">
  <!ELEMENT domiciliacion (#PCDATA)>
]>
<banco>
  <clientes>
    <cliente nif="N12345678Z">
      <nombre>Marta Gil</nombre>
      <prestamo>15000</prestamo>
    </cliente>
    <cliente nif="N87654321X">
      <nombre>Pau Serra</nombre>
    </cliente>
  </clientes>
  <sucursales>
    <sucursal codigo="S01">
      <cuenta codigo="C001">
        <titular cliente="N12345678Z" permisos="todo"/>
        <titular cliente="N87654321X"/>
        <domiciliacion>Luz</domiciliacion>
      </cuenta>
    </sucursal>
  </sucursales>
</banco>
```

El NIF lleva una `N` delante porque un `ID` no puede empezar por un número.

{{% /details %}}

## 2. Validar con una DTD {#p-02}

{{< repasa "ud04-xml/ud04-teoria#t-01" >}}

### 2.1 Leer una DTD {#p-02-1}

Con esta regla, `<!ELEMENT pedido (cliente, producto+, (tarjeta|bizum), nota?)>`, ¿cuáles de estos contenidos son válidos?

1. `<cliente/><producto/><bizum/>`
2. `<cliente/><tarjeta/>`
3. `<cliente/><producto/><producto/><tarjeta/><nota/>`
4. `<cliente/><producto/><tarjeta/><bizum/>`
5. `<producto/><cliente/><bizum/>`

{{% details title="Solución" %}}

1. **Válido.** La nota es opcional.
2. **No válido.** Falta al menos un producto.
3. **Válido.**
4. **No válido.** Hay que elegir tarjeta o bizum, no las dos.
5. **No válido.** El cliente va primero.

{{% /details %}}

### 2.2 Ejercicio guiado: la etiqueta de un detergente {#p-02-2}

Una empresa guarda en XML lo que pone en las etiquetas de sus detergentes. Sigue los pasos y escribe la DTD a la vez.

```xml
<lavado>
  <marca>Omo</marca>
  <consejos>
    <tip icono="fig1.jpg">Separe la ropa blanca</tip>
    <tip>Extienda la ropa al terminar</tip>
  </consejos>
  <almacenamiento>Guardar en un lugar seco</almacenamiento>
  <colores>
    <imagen>fig10.jpg</imagen>
    <tip>Sumerja una esquina en agua</tip>
  </colores>
  <precauciones>
    <precaucion importancia="alta">Mantener fuera del alcance de los niños</precaucion>
    <precaucion>No ingerir</precaucion>
  </precauciones>
</lavado>
```

**Paso 1. Empieza por la raíz.** Escribe sus hijos en orden.

```xml
<!ELEMENT lavado (marca, consejos, almacenamiento, colores, precauciones)>
```

**Paso 2. Los hijos que solo tienen texto.**

```xml
<!ELEMENT marca (#PCDATA)>
<!ELEMENT almacenamiento (#PCDATA)>
```

**Paso 3. Los hijos que tienen otros elementos.** Fíjate en cuáles se repiten.

```xml
<!ELEMENT consejos (tip+)>
<!ELEMENT colores (imagen, tip+)>
<!ELEMENT precauciones (precaucion+)>
```

**Paso 4. Los que quedan, hasta llegar al texto.** Aunque `tip` aparece en dos sitios, **se declara una sola vez**.

```xml
<!ELEMENT imagen (#PCDATA)>
<!ELEMENT tip (#PCDATA)>
<!ELEMENT precaucion (#PCDATA)>
```

**Paso 5. Los atributos.** Unas veces están y otras no, así que son opcionales.

```xml
<!ATTLIST tip icono CDATA #IMPLIED>
<!ATTLIST precaucion importancia (alta|media|baja) #IMPLIED>
```

### 2.3 Dos etiquetas en un documento {#p-02-3}

Llega otro detergente con datos distintos. No tiene marca, almacenamiento ni colores, y en cambio trae componentes y dosificación:

```xml
<lavado>
  <componentes>
    <componente proporcion="menos del 5 %">Jabón y fosfatos</componente>
  </componentes>
  <consejos>
    <tip>No sobrecargue la lavadora</tip>
  </consejos>
  <dosificacion>
    <dosis suciedad="poco" agua="blanda">50 ml</dosis>
    <dosis agua="muydura">20 ml más</dosis>
  </dosificacion>
  <precauciones>
    <precaucion>Provoca irritación ocular</precaucion>
  </precauciones>
</lavado>
```

Mete los dos `lavado` dentro de un elemento raíz `detergentes` y escribe **una única DTD** que valga para ambos.

{{% details title="Pista" %}}
Lo que está en los dos lavados es obligatorio. Lo que solo está en uno lleva `?`. Y el orden tiene que servir para los dos documentos.
{{% /details %}}

{{% details title="Solución" %}}

Cambia la raíz, cambia `lavado` y se añaden los elementos nuevos. El resto de la DTD anterior no se toca.

```xml
<!ELEMENT detergentes (lavado+)>
<!ELEMENT lavado (marca?, componentes?, consejos, almacenamiento?,
                  colores?, dosificacion?, precauciones)>
<!ELEMENT componentes (componente+)>
<!ELEMENT componente (#PCDATA)>
<!ATTLIST componente proporcion CDATA #IMPLIED>
<!ELEMENT dosificacion (dosis+)>
<!ELEMENT dosis (#PCDATA)>
<!ATTLIST dosis
  suciedad (poco|normal|mucho) #IMPLIED
  agua     (blanda|normal|dura|muydura) #REQUIRED>
```

{{% /details %}}

### 2.4 Ponle reglas a tus documentos {#p-02-4}

Escribe la DTD de los ejercicios 1.2 (coches), 1.3 (libros) y 1.4 (música). Para cada uno:

1. Valida el documento hasta que no salga ningún error.
2. **Estropéalo a propósito** de tres formas distintas (quita un elemento obligatorio, cambia el orden, pon un valor que no esté en la lista) y apunta el mensaje que da el validador.

{{% details title="Solución de los coches" %}}

```xml
<!ELEMENT oferta (vehiculo+)>
<!ELEMENT vehiculo (marca, modelo, motor, matricula, kilometros,
                    precio_inicial, precio_oferta, extra*, foto*)>
<!ELEMENT marca (#PCDATA)>
<!ELEMENT modelo (#PCDATA)>
<!ATTLIST modelo color CDATA #REQUIRED>
<!ELEMENT motor (#PCDATA)>
<!ATTLIST motor combustible (gasolina|diesel|hibrido|electrico) #REQUIRED>
<!ELEMENT matricula (#PCDATA)>
<!ELEMENT kilometros (#PCDATA)>
<!ELEMENT precio_inicial (#PCDATA)>
<!ELEMENT precio_oferta (#PCDATA)>
<!ELEMENT extra (#PCDATA)>
<!ATTLIST extra valor CDATA #REQUIRED>
<!ELEMENT foto (#PCDATA)>
```

{{% /details %}}

{{% details title="Solución de los libros" %}}

```xml
<!ELEMENT librerias (libreria+)>
<!ELEMENT libreria (libro+)>
<!ATTLIST libreria nombre CDATA #REQUIRED web CDATA #IMPLIED>
<!ELEMENT libro (titulo, autores, editorial, anyo, web?, precio)>
<!ATTLIST libro isbn  ID #REQUIRED
                nivel (basico|intermedio|avanzado) #REQUIRED>
<!ELEMENT titulo (#PCDATA)>
<!ELEMENT autores (autor+)>
<!ELEMENT autor (#PCDATA)>
<!ELEMENT editorial (#PCDATA)>
<!ELEMENT anyo (#PCDATA)>
<!ELEMENT web (#PCDATA)>
<!ELEMENT precio (#PCDATA)>
<!ATTLIST precio moneda (EUR|USD) "EUR">
```

{{% /details %}}

## 3. Calentamiento con XPath {#p-04}

{{< repasa "ud04-xml/ud04-teoria#t-02" >}}

Los nombres no significan nada a propósito, para que te fijes solo en la **estructura**. Escribe la expresión que selecciona cada cosa y cuenta cuántos nodos esperas. Después compruébalo.

#### Documento A: rutas

```xml
<AAA>
  <BBB/>
  <CCC/>
  <BBB/>
  <DDD>
    <BBB/>
  </DDD>
  <CCC>
    <DDD>
      <BBB/>
      <BBB/>
    </DDD>
  </CCC>
</AAA>
```

1. El elemento raíz `AAA`.
2. Los `CCC` que son hijos de `AAA`.
3. Los `BBB` que son hijos de un `DDD` que es hijo de `AAA`.
4. Todos los `BBB`.
5. Los `BBB` que son hijos de un `DDD`, esté donde esté.
6. Todo lo que hay dentro de `/AAA/CCC/DDD`.
7. Los `BBB` que tienen exactamente 3 ancestros.
8. Todos los elementos.
9. Los `BBB` y los `CCC` que son hijos de `AAA`.

{{% details title="Soluciones" %}}

| N.º | Expresión | Nodos |
|---|---|---|
| 1 | `/AAA` | 1 |
| 2 | `/AAA/CCC` | 2 |
| 3 | `/AAA/DDD/BBB` | 1 |
| 4 | `//BBB` | 5 |
| 5 | `//DDD/BBB` | 3 |
| 6 | `/AAA/CCC/DDD/*` | 2 |
| 7 | `/*/*/*/BBB` | 2 |
| 8 | `//*` | 10 |
| 9 | `/AAA/BBB \| /AAA/CCC` | 4 |

{{% /details %}}

#### Documento B: posición y atributos

```xml
<AAA>
  <BBB id="b1"/>
  <BBB id="b2"/>
  <BBB name="bbb"/>
  <BBB/>
</AAA>
```

10. El primer `BBB`.
11. El último `BBB`.
12. Todos los atributos `id`.
13. Los `BBB` que tienen un atributo `id`.
14. Los `BBB` que tienen algún atributo.
15. Los `BBB` que no tienen ningún atributo.
16. El `BBB` cuyo `id` vale `b1`.

{{% details title="Soluciones" %}}

| N.º | Expresión | Nodos |
|---|---|---|
| 10 | `/AAA/BBB[1]` | 1 |
| 11 | `/AAA/BBB[last()]` | 1 |
| 12 | `//@id` | 2 |
| 13 | `//BBB[@id]` | 2 |
| 14 | `//BBB[@*]` | 3 |
| 15 | `//BBB[not(@*)]` | 1 |
| 16 | `//BBB[@id='b1']` | 1 |

{{% /details %}}

#### Documento C: funciones

```xml
<AAA>
  <BCC>
    <BBB/>
    <BBB/>
    <BBB/>
  </BCC>
  <DDB>
    <BBB/>
    <BBB/>
  </DDB>
  <BEC>
    <CCC/>
    <DBD/>
  </BEC>
</AAA>
```

17. Los elementos cuyo nombre empieza por B.
18. Los elementos que tienen exactamente dos hijos `BBB`.
19. Los elementos que no tienen hijos.

{{% details title="Soluciones" %}}

| N.º | Expresión | Nodos |
|---|---|---|
| 17 | `//*[starts-with(name(), 'B')]` | 7 |
| 18 | `//*[count(BBB) = 2]` | 1 |
| 19 | `//*[not(*)]` | 7 |

{{% /details %}}

## 4. Ejercicios XPath: la universidad {#p-03}

{{< repasa "ud04-xml/ud04-teoria#t-02" >}}

Descarga el [XML de la universidad](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath_ejercicio_universidad.xml) y ábrelo. Antes de empezar, localiza tres cosas: dónde está la lista de carreras, dónde la de asignaturas y cómo se apunta en cada alumno lo que estudia.

Un ejemplo resuelto, el nombre de la universidad: `/universidad/nombre`. Suele haber más de una expresión correcta. Si la tuya da el mismo resultado, está bien.

#### Básicas

1. País de la universidad.
2. Nombres de las carreras.
3. Año del plan de estudios de cada carrera.
4. Nombre de todos los alumnos.
5. Identificadores de todas las carreras.
6. Códigos de las carreras en las que hay algún alumno matriculado.

{{% details title="Soluciones" %}}

**1.** País de la universidad

```text
/universidad/pais
```

Resultado: España.

**2.** Nombres de las carreras

```text
//carrera/nombre
```

Resultado: I.T. Informática, Dipl. Empresariales, Dipl. Relaciones Laborales, Lic. Quimica, Lic. Biología, Lic. Humanidades.

**3.** Año del plan de estudios de cada carrera

```text
//carrera/plan
```

Resultado: 2003, 2001, 2001, 2003, 2001, 1980.

**4.** Nombre de todos los alumnos

```text
//alumno/nombre
```

Resultado: Víctor Manuel, Luisa, Fernando, María.

**5.** Identificadores de todas las carreras

```text
//carrera/@id
```

Resultado: c01, c02, c03, c04, c05, c06.

**6.** Códigos de las carreras en las que hay algún alumno matriculado

```text
//alumno//carrera/@codigo
```

Resultado: c01, c02, c02, c01.

{{% /details %}}

#### Con un filtro

7. Datos de la carrera cuyo `id` es `c01`.
8. Centro en el que se estudia la carrera `c02`.
9. Nombre de las carreras que tienen subdirector.
10. Nombre de los alumnos que hacen proyecto.
11. Apellidos y nombre de los alumnos con beca.
12. Nombre de las asignaturas de la titulación `c04`.
13. Nombre de las asignaturas del segundo trimestre.
14. Nombre de las asignaturas que no tienen 4 créditos teóricos.
15. Código de la carrera que estudia el último alumno.
16. Códigos de las asignaturas que estudian las mujeres.
17. Nombre de los alumnos matriculados en la asignatura `a02`.
18. Códigos de las carreras de los alumnos matriculados en alguna asignatura.
19. Apellidos de todos los hombres.

{{% details title="Soluciones" %}}

**7.** Datos de la carrera cuyo `id` es `c01`

```text
//carrera[@id='c01']
```

Resultado: el elemento `carrera` completo, con su nombre, plan, créditos y centro.

**8.** Centro en el que se estudia la carrera `c02`

```text
//carrera[@id='c02']/centro
```

Resultado: Facultad de Ciencias Sociales.

**9.** Nombre de las carreras que tienen subdirector

```text
//carrera[subdirector]/nombre
```

Resultado: Dipl. Relaciones Laborales.

**10.** Nombre de los alumnos que hacen proyecto

```text
//alumno[estudios/proyecto]/nombre
```

Resultado: Luisa, María.

**11.** Apellidos y nombre de los alumnos con beca

```text
//alumno[@beca]/apellido1
  | //alumno[@beca]/apellido2
  | //alumno[@beca]/nombre
```

Resultado: Pérez, Romero, Fernando.

**12.** Nombre de las asignaturas de la titulación `c04`

```text
//asignatura[@titulacion='c04']/nombre
```

Resultado: Pedagogía, Tecnología de los Alimentos.

**13.** Nombre de las asignaturas del segundo trimestre

```text
//asignatura[trimestre=2]/nombre
```

Resultado: Ingeniería del Software, Pedagogía, Didáctica, Tecnología de los Alimentos, Historia del Pensamiento.

**14.** Nombre de las asignaturas que no tienen 4 créditos teóricos

```text
//asignatura[not(creditos_teoricos=4)]/nombre
```

Resultado: Ofimática, Ingeniería del Software, Tecnología de los Alimentos, Bases de Datos, Historia del Pensamiento.

**15.** Código de la carrera que estudia el último alumno

```text
//alumno[last()]//carrera/@codigo
```

Resultado: c01.

**16.** Códigos de las asignaturas que estudian las mujeres

```text
//alumno[sexo='Mujer']//asignatura/@codigo
```

Resultado: a02, a01, a02, a01, a07.

**17.** Nombre de los alumnos matriculados en la asignatura `a02`

```text
//alumno[.//asignatura/@codigo='a02']/nombre
```

Resultado: Luisa, Fernando, María.

**18.** Códigos de las carreras de los alumnos matriculados en alguna asignatura

```text
//alumno[.//asignatura]//carrera/@codigo
```

Resultado: c01, c02, c02, c01.

**19.** Apellidos de todos los hombres

```text
//alumno[sexo='Hombre']/apellido1
  | //alumno[sexo='Hombre']/apellido2
```

Resultado: Rivas, Santos, Pérez, Romero.

{{% /details %}}

#### Cruzando datos

20. Nombre de la carrera que estudia Víctor Manuel.
21. Nombre de las asignaturas que estudia Luisa.
22. Primer apellido de los alumnos matriculados en Ingeniería del Software.
23. Nombre de las carreras que estudian los alumnos matriculados en Tecnología de los Alimentos.
24. Nombre de los alumnos matriculados en carreras que no tienen subdirector.
25. Nombre de los alumnos de I.T. Informática matriculados en asignaturas con 0 créditos prácticos.
26. Nombre de los alumnos que estudian carreras con un plan anterior a 2002.

{{% details title="Soluciones" %}}

**20.** Nombre de la carrera que estudia Víctor Manuel

```text
//carrera[@id = //alumno[nombre='Víctor Manuel']//carrera/@codigo]/nombre
```

Resultado: I.T. Informática.

**21.** Nombre de las asignaturas que estudia Luisa

```text
//asignatura[@id = //alumno[nombre='Luisa']//asignatura/@codigo]/nombre
```

Resultado: Ofimática, Ingeniería del Software.

**22.** Primer apellido de los alumnos matriculados en Ingeniería del Software

```text
//alumno[.//asignatura/@codigo = //asignatura[nombre='Ingeniería del Software']/@id]/apellido1
```

Resultado: Pérez, Pérez, Avalón.

**23.** Nombre de las carreras que estudian los alumnos matriculados en Tecnología de los Alimentos

```text
//carrera[@id = //alumno[.//asignatura/@codigo = //asignatura[nombre='Tecnología de los Alimentos']/@id]//carrera/@codigo]/nombre
```

Resultado: I.T. Informática.

**24.** Nombre de los alumnos matriculados en carreras que no tienen subdirector

```text
//alumno[.//carrera/@codigo = //carrera[not(subdirector)]/@id]/nombre
```

Resultado: Víctor Manuel, Luisa, Fernando, María.

**25.** Nombre de los alumnos de I.T. Informática matriculados en asignaturas con 0 créditos prácticos

```text
//alumno[.//asignatura/@codigo = //asignatura[creditos_practicos=0]/@id][.//carrera/@codigo = //carrera[nombre='I.T. Informática']/@id]/nombre
```

Resultado: Víctor Manuel.

**26.** Nombre de los alumnos que estudian carreras con un plan anterior a 2002

```text
//alumno[.//carrera/@codigo = //carrera[plan < 2002]/@id]/nombre
```

Resultado: Luisa, Fernando.

{{% /details %}}

> [!NOTE]
> En algunas soluciones salen códigos repetidos, porque dos personas estudian lo mismo. XPath 1.0 no quita los repetidos. A partir de XPath 2.0 existe `distinct-values()`, que hace lo mismo que `DISTINCT` en SQL.

> [!WARNING]
> **Error típico en este documento:** la palabra `asignatura` aparece en dos sitios con significados distintos. En la lista general tiene `id` y `nombre`. Dentro de un alumno solo tiene `codigo`. Lo mismo pasa con `carrera`.

## Material descargable

[Ejercicios de XPath en PDF](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath_ejercicios.pdf) · [en ODT](https://lorenalresusta.github.io/LM/xml/ficheros/tema03_xml_xpath_ejercicios.odt)
