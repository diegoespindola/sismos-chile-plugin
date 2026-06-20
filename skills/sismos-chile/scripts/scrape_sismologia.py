import argparse
import json
import urllib.request

from bs4 import BeautifulSoup

URL = "https://www.sismologia.cl/"


def obtener_sismos(cantidad: int):
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")

    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table", class_="sismologia")
    if table is None:
        raise RuntimeError("No se encontró <table class=\"sismologia\"> en la página")

    rows = table.find_all("tr")[1:cantidad + 1]  # fila 0 es el encabezado

    sismos = []
    for row in rows:
        cells = row.find_all("td")
        fecha_lugar_cell = cells[0]
        link = fecha_lugar_cell.find("a")
        fecha_local = link.get_text(strip=True)
        detalle_url = link["href"]
        if detalle_url.startswith("/"):
            detalle_url = "https://www.sismologia.cl" + detalle_url

        texto_celda = fecha_lugar_cell.get_text(separator="\n", strip=True)
        lugar = texto_celda.split("\n", 1)[1].strip() if "\n" in texto_celda else ""

        sismos.append({
            "fecha_local": fecha_local,
            "lugar": lugar,
            "profundidad": cells[1].get_text(strip=True),
            "magnitud": cells[2].get_text(strip=True),
            "url": detalle_url,
        })

    return sismos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scraper de últimos sismos en sismologia.cl")
    parser.add_argument("-n", "--cantidad", type=int, default=5, help="Cantidad de sismos a obtener (default: 5)")
    parser.add_argument("-o", "--output", default="ultimos_sismos.json", help="Archivo JSON de salida")
    args = parser.parse_args()

    sismos = obtener_sismos(args.cantidad)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(sismos, f, ensure_ascii=False, indent=2)

    print(f"Guardados {len(sismos)} sismos en {args.output}")
