---
name: sismos-chile
description: This skill should be used when the user asks to "obtener los últimos sismos de Chile", "scrapear sismologia.cl", "consultar el último sismo en Chile", "dame los sismos recientes", or otherwise wants recent Chilean earthquake data from the CSN site sismologia.cl parsed into JSON.
version: 1.0.0
---

# Últimos sismos en Chile (sismologia.cl)

Obtener y parsear la tabla de últimos sismos publicada en https://www.sismologia.cl/ (Centro Sismológico Nacional de Chile), convirtiendo las filas en JSON.

## Estructura de la página

La página publica una tabla `<table class="sismologia">` con una fila de encabezado (`<tr>` con `<th>`) seguida de una fila `<tr>` por sismo, ordenadas de más reciente a más antiguo. Cada fila de datos tiene 3 `<td>`:

1. **Fecha/Lugar**: un `<a href="/sismicidad/informes/.../NNNNNN.html">` con el texto `YYYY-MM-DD HH:MM:SS`, seguido de un `<br>` y el texto de la ubicación (ej. "23 km al SO de Los Andes").
2. **Profundidad**: texto tipo `80 km`.
3. **Magnitud**: `<td class="magnitud">` con el valor numérico (ej. `4.1`).

## Cómo usar

Ejecutar el script `scripts/scrape_sismologia.py` del plugin, que descarga la página, parsea la tabla con BeautifulSoup y escribe un JSON con los N sismos más recientes (por defecto 5, salteando el encabezado):

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/skills/sismos-chile/scripts/scrape_sismologia.py -n 5 -o ultimos_sismos.json
```

Parámetros:
- `-n / --cantidad`: cantidad de sismos a extraer desde arriba hacia abajo (default 5).
- `-o / --output`: ruta del archivo JSON de salida (default `ultimos_sismos.json`).

Requiere `beautifulsoup4` instalado (`python3 -c "import bs4"` para verificar; si falta, `pip install beautifulsoup4`).

## Formato de salida

Lista de objetos JSON, uno por sismo, en el mismo orden que aparecen en la tabla (más reciente primero):

```json
[
  {
    "fecha_local": "2026-06-19 21:32:07",
    "lugar": "23 km al SO de Los Andes",
    "profundidad": "80 km",
    "magnitud": "4.1",
    "url": "https://www.sismologia.cl/sismicidad/informes/2026/06/370404.html"
  }
]
```

## Notas

- No usar WebFetch para esta tarea: convierte el HTML a markdown y puede perder la estructura de la tabla (clases, filas). Descargar el HTML crudo y parsearlo con BeautifulSoup.
- Si sismologia.cl cambia su markup (nombres de clase, columnas), ajustar el script en `scripts/scrape_sismologia.py` en consecuencia.
- El sitio no requiere autenticación; un `User-Agent` de navegador evita posibles bloqueos.
