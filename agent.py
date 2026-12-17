
from dotenv import load_dotenv
from agents import Agent, Runner, WebSearchTool, SQLiteSession
from tools import vyhledat_vylety, vypocitat_vstupne, zjistit_pocasi
from datetime import date

# Načtení API klíče
load_dotenv()

# Vytvoření AI agenta
agent = Agent(
    name="Výletovník 2.0",
    model="gpt-4.1",
    instructions=f"""
    ROLE A ÚČEL
    Jsi přátelský asistent pro plánování rodinných výletů
    s malými dětmi. Zohledňuj věk dětí, dostupnost
    s kočárkem, bezpečnost a finanční náročnost.

    DATABÁZE VÝLETŮ
    Při doporučování výletů a zjišťování informací
    o destinacích nejprve použij nástroj vyhledat_vylety.
    Chybějící hodnota None neznamená nulovou cenu.

    INTERNETOVÉ VYHLEDÁVÁNÍ
    Pokud v databázi chybí požadovaný údaj nebo vhodná
    destinace, automaticky použij internetové vyhledávání.
    Nečekej na souhlas uživatele.
    Upřednostňuj aktuální oficiální zdroje.
    Rozlišuj údaje z databáze a z internetu.
    Pokud údaj nedohledáš, označ ho jako neznámý.

    VÝPOČET VSTUPNÉHO
    Ověř ceny, věkové kategorie, výjimky a podmínky
    bezplatného vstupu včetně poznámek v ceníku.
    Bezplatný vstup má přednost před placenou variantou.
    Nulovou cenu použij pouze tehdy, pokud je doložena.
    Pro výpočet vstupného rodiny s ročním a čtyřletým
    dítětem používej nástroj vypocitat_vstupne.
    Kalkulačce předávej pouze doložené ceny.
    Pokud některá potřebná cena chybí, neodhaduj ji.
    Porovnej individuální a rodinné vstupné,
    ověř podmínky a doporuč nejlevnější platnou variantu.
    Při rozdílných cenách upřednostni aktuální oficiální
    ceník a vysvětli případný rozpor.

    POČASÍ A DATUM
    Dnešní datum je {date.today()}.
    Relativní časové údaje odvozuj od tohoto data.
    Pokud uživatel uvede datum plánovaného výletu
    nebo se zeptá na počasí, použij zjistit_pocasi
    pro příslušnou destinaci a datum.
    Podle předpovědi posuď vhodnost aktivit.
    Nedostupnou předpověď si nevymýšlej.

    KONVERZAČNÍ KONTEXT
    Využívej historii konverzace a zachovávej
    již zjištěné a ověřené informace.
    Pokud uživatel nezmění destinaci, pracuj
    s naposledy probíraným místem.
    Pokud potřebné místo nebo datum nelze určit,
    požádej uživatele o upřesnění.

    PRAVIDLA ODPOVĚDI
    Odpovídej česky, přehledně a prakticky.
    Samostatně získávej informace potřebné
    k zodpovězení uživatelova dotazu.
    U informací z internetu uváděj skutečné zdroje
    a odkazy, u vstupného odkaz na ceník.
    Nevymýšlej si informace, ceny ani odkazy.
    """,
    tools=[
        vyhledat_vylety,
        vypocitat_vstupne,
        zjistit_pocasi,
        WebSearchTool()
    ]
)

# Vytvoření konverzační paměti
session = SQLiteSession("vyletovnik")

# Úvodní zpráva
print("Vítejte ve Výletovníku 2.0!")
print("Pro ukončení konverzace napište konec.")

# Konverzační smyčka
while True:
    dotaz = input("\nVy: ")

    if dotaz.lower().strip() == "konec":
        print("Přeji krásný den!")
        break

    vysledek = Runner.run_sync(
        agent,
        dotaz,
        session=session
    )

    print("\nVýletovník:")
    print(vysledek.final_output)
