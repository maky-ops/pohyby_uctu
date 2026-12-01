# Pohyby na účtech
Semestrální práce OOP: Rozlišení pohybů na příjmy, výdaje a pohyb mezi vlastními účty

Program byl vytvořen pro Python ve verzi 3.14 v rozhraní VS Code. 
Schéma programu je uvedeno níže na obrázku. Podstata programu leží v importu dat ve formátu .csv z vícero bankovních účtů, které jsou považovány za "moje účty". Data ve formě jednotlivých transakcí na mých účtech jsou postupně rozřazeny mezi pohyb mezi mými účty, příjem (kladná externí transakce) a výdaj (záporná externí transakce).
Dalším krokem programu je kategorizace výdajů. Ta probíhá ve dvou vlnách. Nejprve je snaha vytřídit co největší počet výdajů podle předdefinovaných klíčových slov nacházejících se v popisu transakce. Nezařazené výdaje je následně možné třídit za pomocí GeminiAI.

Propojení na GeminiAI probíhá pomocí API. K připojení je zapotřebí API klíč. Ten je možné zobrazit, případně vygenerovat na stránce:

https://aistudio.google.com/api-keys

Nejprve je nutné se přihlásit, získání klíče je zdarma. Program vás vyzve k zadání klíče. **Po vložení se klíč nezobrazí!** Není to chyba, ale bezpečnostní prvek. 
Po úspěšném zadání klíče je do Gemini AI odeslán prompt vyžadující přesný formát odpovědi. V ideálním případě Gemini AI vrátí doplněné kategorie výdajů. Bohužel časným jevem je error ze strany Gemini AI z důvodu přetížení API. V takovém případě zůstanou výdaje v kategorii "ostatní", program proběhne bez erroru.

Dále jsou seřazeny všechny transakce podle datumu a vypsány v jednotném formátu včetně typu transakce a případně kategorie výdaje. Tento výpis je možné exportovat do souboru .csv. 

Grafickým výstupem programu je sloupcový graf zobrazující příjmy, výdaje a pohyby v jednotlivých měsících a koláčový graf zobrazující hodnotu výdajů v jednotlivých kategoriích.

### Schéma programu
![Schéma programu](schema_struktury.png)
## Instalace knihoven
Program pracuje s 2 externími knihovnami, které je potřeba mít nainstalovené před spuštěním programu. 
Obě knihovny jsou instalovány zadáním jednoduchého příkazu do Terminálu.

1) Knihovna pro vytvoření grafů:
 ``` bash
 pip install matplotlib
 ```

2) Knihovna pro napojení na GeminiAPI
```bash
pip install google-genai
```

### Instalace rozšíření VS Code
V rámci instalací doporučuji také instalaci rozšíření Rainbow CSV, které usnadňuje orientaci v .csv souborech v prostředí VS Code. Jedná se pouze o estetický jev, tato část nemá vliv na funkčnost. 

*Otevřít program VS Code -> Extensions -> vyhledat Rainbow CSV -> Nainstalovat*

## Spuštění programu
Prvním krokem je získání dat. Seznam transakcí ve formátu .csv je možné stáhnout z internetového bankovnictví za libovolné období. Každá banka exportuje data v mírně odlišném formátu, program je připraven pro data od banky Moneta a pro data od banky ČSOB. V případě dat od ČSOB je nutno nejprve ručně umazat záhlaví dat (první řádek).

V počítači je připravena libovolní složka (např.: *pohyby_uctu*), v této složce je uložen `kod.py`, složka s testovacími daty *testovaci_data* a dále je v ní vytvořena složka *data*. Ve složce *data* jsou uloženy reálné stažené .csv soubory. 
V programu na řádku 267 a dále jsou uvedeny konkrétní zdroje ve formátu:
`"data/nazev_souboru.csv"`.

Program je tedy nutné v této části přizpůsobit. U testovacích dat vypadá program takto:
```bash
zdroje = [
        CsobCsvZdroj("testovaci_data/csob_bezny.csv"),
        MonetaCsvZdroj("testovaci_data/moneta_bezny.csv"),
            ]
```

V případě reálných dat ve složce *data* může vypadat například takto:
```bash
zdroje = [
        CsobCsvZdroj("data/csob_bezny2.csv"),
        CsobCsvZdroj("data/csob_sporici2.csv"),
        MonetaCsvZdroj("data/moneta_bezny2.csv"),
        MonetaCsvZdroj("data/moneta_sporici2.csv")
            ]
```
Je nutné dávat pozor na uvozující část programu, kde uživatel vybírá, zda se jedná o data od CSOB nebo Monety.

![Struktura složky](struktura_slozky.png)

Pro spuštění se uživatel nachází ve složce, ve které je `kod.py`. Program je spuštěn vložením následujícího příkazu do terminálu:
```bash
python kod.py
```
Po spuštění je interaguje uživatel s programem v terminálu. Pokud je položena otázka, odpovídá uživatel pouze *a* nebo *n* (a = ano, n = ne). Případně na vyzvání zadá uživatel API klíč.

Program doběhne (aby se tak stalo, musí být zodpovězeny otázky) v moment, kdy jsou zobrazeny výsledné grafy.

## Alternativa importu dat
Program aktuálně využívá načtení dat ze souboru, které si sám uživatel musí nechat vygenerovat, stáhnout a načíst do programu. Alternativní možností, která by tento proces urychlovala, je užití API. Banka zpřístupňuje......
potřeba schválení ČNB...