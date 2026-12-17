# Výletovník 2.0

## 1. Představení projektu

Výletovník 2.0 je AI agent, který pomáhá s plánováním rodinných výletů s malými dětmi.

Projekt navazuje na mého původního Výletovníka, kterého jsem vytvořila v n8n. Tentokrát jsem si chtěla vyzkoušet vytvoření vlastního agenta pomocí Pythonu a naučit se pracovat s některým z dostupných frameworků.

Agent zohledňuje především:

- vhodnost výletu pro malé děti,
- dostupnost s kočárkem,
- cenu vstupného,
- předpověď počasí,
- vhodnost venkovních a vnitřních aktivit.

Výletovníka jsem zatím vytvořila především pro vlastní potřeby, proto je databáze výletů i kalkulačka vstupného přizpůsobena rodině s ročním a čtyřletým dítětem.

Tím jsem si jako začátečnice zjednodušila práci s různými cenovými kategoriemi a podmínkami vstupného. I přes toto zjednodušení jsem během testování narazila na problémy se správným vyhodnocováním cen.

Mým cílem tedy nebylo vytvořit univerzální aplikaci pro všechny rodiny, ale vyzkoušet si fungování AI agenta na konkrétním příkladu, který bych sama mohla prakticky využít.

## 2. Použité technologie

- Python
- Visual Studio Code
- OpenAI Agents SDK
- GPT-4.1
- Excel
- Open-Meteo API

## 3. Princip fungování agenta

Agent využívá princip ReAct. Na základě dotazu uživatele se sám rozhoduje, které nástroje potřebuje použít. Podle získaných výsledků může využít další nástroje nebo vytvořit výslednou odpověď.

Například pokud se uživatel zeptá na cenu rodinného výletu, agent by měl:

1. Vyhledat destinaci v databázi.
2. Dohledat případné chybějící informace na internetu.
3. Vypočítat celkové vstupné pomocí kalkulačky.
4. Porovnat individuální a rodinné vstupné.
5. Doporučit nejvýhodnější variantu.

Pořadí nástrojů není pevně naprogramované. O jejich použití rozhoduje jazykový model na základě instrukcí a dostupných informací.

Agent má také konverzační paměť, díky které může reagovat na navazující dotazy. Uživatel se tak může například nejprve zeptat na cenu vstupného a následně na počasí, aniž by musel znovu uvádět název destinace.

Agentovi je při spuštění předáno také aktuální datum, aby dokázal pracovat s časovými údaji, jako jsou dnes, zítra nebo tuto sobotu.

## 4. Nástroje agenta

Agent má k dispozici celkem čtyři nástroje. Tři jsou vytvořené v Pythonu a čtvrtý poskytuje přímo OpenAI.

### Databáze výletů – vyhledat_vylety

Načítá informace z Excelu, který obsahuje databázi 20 výletů. Agent v získaných datech vyhledává vhodné destinace a informace o nich.

Databáze obsahuje například název a lokalitu výletu, dostupnost s kočárkem, ceny vstupného, podmínky návštěvy a odkazy na zdroje.

Některé informace v databázi záměrně chybí, abych si mohla vyzkoušet, zda je agent dokáže samostatně dohledat na internetu.

### Kalkulačka – vypocitat_vstupne

Vypočítává celkovou cenu individuálního vstupného pro zadaný počet dospělých, jedno roční a jedno čtyřleté dítě.

Podle instrukcí by měl agent nejprve zjistit ceny jednotlivých vstupenek z databáze nebo internetu a následně je předat jako vstupní parametry kalkulačce. Kalkulačka provádí samotný výpočet, ale neověřuje správnost předaných cen.

Kalkulačka je zatím přizpůsobena konkrétnímu složení rodiny a není univerzální.

### Počasí – zjistit_pocasi

Pomocí Open-Meteo API získává předpověď počasí pro zadané město a datum.

Nástroj nejprve zjistí zeměpisné souřadnice města a následně pomocí těchto souřadnic získá předpověď počasí.

Agent může podle výsledku posoudit, zda je vhodnější venkovní, nebo vnitřní výlet.

### Internetové vyhledávání – WebSearchTool

Nástroj poskytovaný OpenAI, který umožňuje dohledávat informace na internetu, například chybějící ceny vstupného nebo nové destinace.

Podle instrukcí by měl agent upřednostňovat oficiální stránky jednotlivých destinací a uvádět odkazy na zdroje.

## 5. Posouzení využití MCP

Při tvorbě agenta jsem zvažovala také využití MCP (Model Context Protocol). MCP umožňuje připojit k agentovi různé nástroje a zdroje dat tak, aby je mohly využívat i jiné AI aplikace.

Nakonec jsem se rozhodla využít nástroje, které nabízí OpenAI Agents SDK, a vytvořit si vlastní funkce v Pythonu. Tento postup pro mě jako začátečnici byl jednodušší na pochopení i samotnou realizaci.

Zároveň jsem si díky tomu mohla vyzkoušet, jak jednotlivé nástroje fungují a jak například probíhá komunikace s externím API.

Protože je Výletovník zatím malý samostatný projekt, nepovažovala jsem využití MCP za nezbytné.

Pokud bych v budoucnu chtěla projekt rozšířit, mohla bych pomocí MCP například připojit již existující nástroje pro plánování tras, práci s kalendářem nebo čtení dat z Google Sheets, pokud by pro ně byly dostupné vhodné MCP servery.

## 6. Struktura projektu

- `agent.py` – hlavní soubor obsahující agenta, jeho instrukce a konverzační smyčku.
- `tools.py` – vlastní nástroje agenta.
- `vyletnik-2-0.xlsx` – databáze rodinných výletů.
- `requirements.txt` – seznam potřebných knihoven.
- `.env.example` – šablona pro nastavení API klíče.
- `.gitignore` – seznam souborů a složek, které nemají být zveřejněny.
- `README.md` – dokumentace projektu.
