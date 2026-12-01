# pohyby_uctu
Semestrální práce OOP: Rozlišení pohybů na příjmy, výdaje a pohyb mezi vlastními účty

Program byl vytvořen pro Python ve verzi 3.14 v rozhraní VS Code. 
Schéma programu je uvedeno níže na obrázku. Podstata programu leží v importu dat z vícero bankovních účtů, které jsou považovány za "moje účty". Data ve formě jednotlivých transakcí na mých účtech jsou postupně rozřazeny mezi pohyb mezi mými účty, příjem (kladná externí transakce) a výdaj (záporná externí transakce).
Dalším krokem programu je kategorizace výdajů. Ta probíhá ve dvou vlnách. Nejprve je snaha vytřídit co největší počet výdajů podle předdefinovaných klíčových slov nacházejících se v popisu transakce. Nezařazené výdaje je následně možné třídit za pomocí GeminiAI.

Propojení na GeminiAI probíhá pomocí API. K připojení je zapotřebí API klíč. Ten je možné zobrazit, případně vygenerovat na stránce:

https://aistudio.google.com/api-keys

Nejprve je nutné se přihlásit, získání klíče je zdarma.

Pro lepší přehlednost .csv souborů v prostředí VS Code bylo nainstalováno rozšíření Rainbow CSV. 

 -> VS Code -> Extensions -> vyhledat Rainbow CSV -> Nainstalovat

Knihovna pro grafy
pip install matplotlib

Knihovna na Gemini
pip install google-genai

Získání klíče
https://aistudio.google.com/api-keys