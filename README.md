# sismos-chile

Plugin de Claude Code que agrega una skill para obtener los últimos sismos registrados en Chile, vía scraping de [sismologia.cl](https://www.sismologia.cl/) (Centro Sismológico Nacional).

## Instalación

### Local (desarrollo/prueba)

```bash
claude --plugin-dir /ruta/a/sismos-chile-plugin
```

### Desde un marketplace

Si este repo está agregado como marketplace (propio o de un tercero):

```
/plugin marketplace add diegoespindola/sismos-chile-plugin
/plugin install sismos-chile
```

## Uso

Una vez instalado, pedile a Claude Code algo como:

> dame los últimos sismos de Chile

La skill `sismos-chile` se activa automáticamente y devuelve un JSON con los sismos más recientes (fecha, lugar, profundidad, magnitud, url al informe).

## Requisitos

- Python 3 con `beautifulsoup4` instalado (`pip install beautifulsoup4`).

## Estructura

```
sismos-chile-plugin/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── sismos-chile/
│       ├── SKILL.md
│       └── scripts/
│           └── scrape_sismologia.py
└── README.md
```
