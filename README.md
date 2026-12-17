# Lenguajes de marcas y sistemas de gestión de información

Apuntes del módulo 0373 (1.º de DAM, DAW y ASIR).

**Web de la asignatura:** https://lorenalresusta.github.io/LM/

Adaptados al formato común del [Portal de apuntes de FP](https://lorenalresusta.github.io/FP/) a partir de los materiales publicados en [fxblascob.github.io/lm](https://fxblascob.github.io/lm/) ([repositorio](https://github.com/fxblascob/lm)). La procedencia completa está en la página *Bibliografía* de la web.

## Contenido

| Unidad | Carpeta |
|---------|---------|
| UD1. Introducción a los lenguajes de marcas | `content/ud01-introduccion` |
| UD2. HTML | `content/ud02-html` |
| UD3. CSS | `content/ud03-css` |
| UD4. XML | `content/ud04-xml` |
| UD5. JavaScript | `content/ud05-javascript` |
| UD6. PHP | `content/ud06-php` |
| Bibliografía | `content/bibliografia` |

Los ejemplos, ejercicios, soluciones, imágenes y PDF se sirven tal cual desde `static/`, con la misma ruta que en la web original (`static/html/…`, `static/css/…`, etc.). Las direcciones antiguas de cada lección redirigen a su página nueva.

## Cómo editar

- La portada está en `content/_index.md`.
- Cada unidad es una carpeta con su `_index.md`; cada apartado es una subcarpeta con su texto en `index.md`.
- El orden de los apartados lo marca `weight` en la cabecera de cada archivo.
- `tools/convertir_apuntes.py` es el script que convirtió las páginas originales (uso: `python3 tools/convertir_apuntes.py ORIGEN DESTINO`). Al volver a ejecutarlo se sobrescriben las unidades, así que los cambios hechos a mano en `content/ud0*` se perderían.
- Al subir cambios a `main`, GitHub Actions genera la web con [Hugo](https://gohugo.io/) y el tema [Relearn](https://mcshelby.github.io/hugo-theme-relearn/) y la publica en unos minutos.
