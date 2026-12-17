from agents import function_tool
from openpyxl import load_workbook
from pathlib import Path
import requests


@function_tool
def vyhledat_vylety() -> str:
    """
    Načte databázi rodinných výletů z Excelu.
    Vrací informace o destinacích, dostupnosti
    s kočárkem, vstupném a dalších podmínkách.
    """

    cesta = Path(__file__).parent / "vyletnik-2-0.xlsx"

    workbook = load_workbook(cesta, data_only=True)
    sheet = workbook.active

    radky = list(sheet.values)
    hlavicky = radky[0]

    vylety = []

    for radek in radky[1:]:
        if not any(hodnota is not None for hodnota in radek):
            continue

        vylet = dict(zip(hlavicky, radek))
        vylety.append(vylet)

    workbook.close()

    print("\n[TOOL] Načítám výlety z Excelu.")

    return str(vylety)



@function_tool
def vypocitat_vstupne(
    pocet_dospelych: int,
    cena_dospely: float,
    cena_dite_1_rok: float,
    cena_dite_4_roky: float
) -> float:
    """
    Vypočítá celkové individuální vstupné pro rodinu
    s ročním a čtyřletým dítětem.
    Všechny ceny jsou v českých korunách.
    """

    celkem = (
        pocet_dospelych * cena_dospely
        + cena_dite_1_rok
        + cena_dite_4_roky
    )

    print("\n[TOOL] Počítám vstupné:")
    print(f"Počet dospělých: {pocet_dospelych}")
    print(f"Cena za dospělého: {cena_dospely} Kč")
    print(f"Cena za roční dítě: {cena_dite_1_rok} Kč")
    print(f"Cena za čtyřleté dítě: {cena_dite_4_roky} Kč")
    print(f"Celkem: {celkem} Kč")

    return celkem

@function_tool
def zjistit_pocasi(mesto: str, datum: str) -> str:
    """
    Zjistí předpověď počasí pro zadané město a datum.
    Datum musí být ve formátu YYYY-MM-DD.
    Vrací minimální a maximální teplotu,
    pravděpodobnost srážek a rychlost větru.
    """

    print(f"\n[TOOL] Zjišťuji počasí: {mesto}, {datum}")

    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": mesto,
            "count": 1,
            "language": "cs",
            "countryCode": "CZ"
        },
        timeout=15
    )
    geo.raise_for_status()
    geo_data = geo.json()

    if not geo_data.get("results"):
        return "Město nebylo nalezeno."

    poloha = geo_data["results"][0]

    pocasi = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": poloha["latitude"],
            "longitude": poloha["longitude"],
            "daily": (
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max,"
                "wind_speed_10m_max"
            ),
            "timezone": "Europe/Prague",
            "start_date": datum,
            "end_date": datum
        },
        timeout=15
    )

    if not pocasi.ok:
        return "Předpověď pro zadané datum není dostupná."

    return str(pocasi.json())

