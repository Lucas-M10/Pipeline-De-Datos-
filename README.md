# Pipeline de Datos - Books to Scrape

Este proyecto consiste en el desarrollo de un pipeline de datos en Python que extrae información de libros desde el sitio **Books to Scrape**, enriquece los datos utilizando APIs externas y almacena la información procesada en una base de datos SQLite.

El objetivo principal del proyecto es aplicar técnicas de scraping, consumo de APIs, transformación de datos, modelado relacional y consultas SQL.

---

## Tecnologías utilizadas

- Python
- Requests
- BeautifulSoup
- JSON
- SQLite
- Open Library API
- Wikidata API

---

## Descripción del proyecto

El proyecto realiza la extracción automática de información de libros desde una página web mediante web scraping.  
Luego, los datos obtenidos se complementan con información adicional de los autores mediante APIs externas.

Posteriormente, la información se organiza en estructuras de datos, se guarda en archivos JSON y finalmente se carga en una base de datos SQLite normalizada.

---

## Datos extraídos

Desde el sitio Books to Scrape se obtienen los siguientes datos:

- Título del libro
- Precio
- Rating o calificación
- Categoría
- URL del libro

A través de APIs externas se obtiene información adicional de los autores:

- Nombre del autor
- Año de nacimiento
- Nacionalidad
- ID externo
- Cantidad de obras conocidas
- Fuente de la API

---

## Estructura de la base de datos

La base de datos está compuesta por las siguientes tablas:

### `authors`

Almacena la información de los autores.

Campos principales:

- `id_author`
- `author_name`
- `birth_day`
- `country`
- `external_api_id`
- `total_known_works`
- `api_source`

### `categories`

Almacena las categorías de los libros.

Campos principales:

- `id_category`
- `category_name`

### `books`

Almacena la información de los libros.

Campos principales:

- `id_book`
- `title`
- `price`
- `rating`
- `id_category`

### `book_author`

Tabla intermedia que relaciona libros con autores.

Campos principales:

- `id_book`
- `id_author`

Esta tabla permite representar la relación entre libros y autores.

---

## Modelo relacional

El modelo de la base de datos utiliza claves primarias y claves foráneas para relacionar las tablas.

Relaciones principales:

- Un libro pertenece a una categoría.
- Una categoría puede tener varios libros.
- Un libro puede estar relacionado con uno o más autores.
- Un autor puede estar relacionado con varios libros.
- La tabla `book_author` permite relacionar `books` con `authors`.

---

## Proceso del pipeline

El flujo general del proyecto es el siguiente:

1. Realizar scraping del sitio Books to Scrape.
2. Extraer información básica de cada libro.
3. Consultar APIs externas para obtener información de los autores.
4. Guardar los datos procesados en archivos JSON.
5. Crear la base de datos SQLite.
6. Crear las tablas principales y la tabla intermedia.
7. Insertar los datos procesados en la base de datos.
8. Ejecutar consultas SQL para analizar la información.
9. Crear índices para comparar el rendimiento de las consultas.

---

## Archivos generados

Durante la ejecución del proyecto se generan archivos JSON con los datos procesados:

- `libros_completos.json`
- `autores.json`
- `categorias.json`

También se genera la base de datos:

- `books.db`

---

## Consultas SQL realizadas

El proyecto incluye consultas SQL para analizar la información almacenada, entre ellas:

- Autores de Estados Unidos con más de 200 obras conocidas.
- Libros de la categoría Fantasy con precio menor o igual a 30.
- Cantidad de libros por categoría.
- Autores con peor promedio de rating, considerando mínimo 5 libros.
- Ranking de países con más libros con rating mayor a 3 estrellas.

En la última consulta se utiliza una subconsulta y una función de ventana `RANK() OVER()` para generar un ranking por país.

---

## Optimización

Se realiza una comparación de rendimiento utilizando índices en SQLite.

Para esto se mide el tiempo de ejecución de una consulta antes y después de crear un índice sobre la columna `rating` de la tabla `books`.

Esto permite analizar cómo los índices pueden mejorar el rendimiento de las consultas en una base de datos.

---
