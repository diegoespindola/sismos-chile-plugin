# sismos-chile

Plugin de Claude Code que agrega una skill para obtener los últimos sismos registrados en Chile, vía scraping de [sismologia.cl](https://www.sismologia.cl/) (Centro Sismológico Nacional).

## Instalación

### Local (desarrollo/prueba)

```bash
claude --plugin-dir /ruta/a/sismos-chile-plugin
```

### Desde este repo como marketplace

Este repo es a la vez el plugin y su propio marketplace (`.claude-plugin/marketplace.json`). Cualquiera puede agregarlo e instalarlo así:

```
/plugin marketplace add diegoespindola/sismos-chile-plugin
/plugin install sismos-chile@sismos-chile-plugin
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
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   └── sismos-chile/
│       ├── SKILL.md
│       └── scripts/
│           └── scrape_sismologia.py
└── README.md
```
