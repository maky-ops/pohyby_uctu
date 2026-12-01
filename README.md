# Pohyby na účtech
Semestrální práce OOP: Rozlišení pohybů na příjmy, výdaje a pohyb mezi vlastními účty

Program byl vytvořen pro Python ve verzi 3.14 v rozhraní VS Code. 
Schéma programu je uvedeno níže na obrázku. Podstata programu leží v importu dat ve formátu .csv z vícero bankovních účtů, které jsou považovány za "moje účty". Data ve formě jednotlivých transakcí na mých účtech jsou postupně rozřazeny mezi pohyb mezi mými účty, příjem (kladná externí transakce) a výdaj (záporná externí transakce).
Dalším krokem programu je kategorizace výdajů. Ta probíhá ve dvou vlnách. Nejprve je snaha vytřídit co největší počet výdajů podle předdefinovaných klíčových slov nacházejících se v popisu transakce. Nezařazené výdaje je následně možné třídit za pomocí GeminiAI.

Propojení na GeminiAI probíhá pomocí API. K připojení je zapotřebí API klíč. Ten je možné zobrazit, případně vygenerovat na stránce:

https://aistudio.google.com/api-keys

Nejprve je nutné se přihlásit, získání klíče je zdarma. Program vás vyzve k zadání klíče. Po vložení se klíč nezobrazí! Není to chyba, ale bezpečnostní prvek. 
Po úspěšném zadání klíče je do Gemini AI odeslán prompt vyžadující přesný formát odpovědi. V ideálním případě Gemini AI vrátí doplněné kategorie výdajů. Bohužel časným jevem je error ze strany Gemini AI z důvodu přetížení API. V takovém případě zůstanou výdaje v kategorii "ostatní", program proběhne bez erroru.

Dále jsou seřazeny všechny transakce podle datumu a vypsány v jednotném formátu včetně typu transakce a případně kategorie výdaje. Tento výpis je možné exportovat do souboru .csv. 

Grafickým výstupem programu je sloupcový graf zobrazující příjmy, výdaje a pohyby v jednotlivých měsících a koláčový graf zobrazující hodnotu výdajů v jednotlivých kategoriích.

Pro lepší přehlednost .csv souborů v prostředí VS Code bylo nainstalováno rozšíření Rainbow CSV. 

 -> VS Code -> Extensions -> vyhledat Rainbow CSV -> Nainstalovat

Knihovna pro grafy
pip install matplotlib

Knihovna na Gemini
pip install google-genai

Získání klíče
https://aistudio.google.com/api-keys
# Schéma programu
# Stažení knihoven
Program pracuje s 2 externími knihovnami, které je potřeba mít nainstalovené před spuštěním programu. 
Obě knihovny jsou instalovány zadáním jednoduchého příkazu do Terminálu.

1) Knihovna pro vytvoření grafů
příkaz:     pip install matplotlib

2) Knihovna pro napojení na GeminiAPI
příkaz:     pip install google-genai

# Spuštění programu
# Alternativa importu dat