# Deck Pro Fold

Prototyp składanej konsoli z tabletem Lenovo Legion Go 2 i kontrolerem Steam Controller drugiej generacji. Dolna skorupa łączy oba mocowania zawiasów z kołyską pada. Jej środkowa część ma grubość 2,8 mm i zwęża się między dłońmi, dzięki czemu gracz trzyma oryginalne uchwyty kontrolera.

**[Pobierz złożenie STEP do FreeCAD](exports/reinforced/deck-pro-fold.step)** · [Sześć części STL](exports/reinforced) · [Dokumentacja mechaniczna](docs/reinforced.md)

## Widoki modelu CAD

![Otwarta konsola przy kącie 105°, widziana od strony gracza](exports/previews/reinforced.png)

| Tył klapy i mocowanie zawiasów | Profil boczny przy 105° |
| --- | --- |
| ![Widok od tyłu](exports/previews/reinforced-rear.png) | ![Widok z boku](exports/previews/reinforced-side.png) |

**Spód podstawy.** Na tym ujęciu widać tylną belkę, otwory pod palce i środkową kołyskę pomiędzy odsłoniętymi uchwytami.

![Kołyska i Steam Controller od spodu](exports/previews/reinforced-underside.png)

Rendery i STEP wykorzystują oficjalną powierzchnię obudowy Valve. Tablet odwzorowano bryłą o wymiarach katalogowych Lenovo **206 × 136,7 × 22,95 mm**. Grafika ekranu jest ilustracyjna.

## Ile może ważyć zestaw?

**Około 1,285 kg** w modelu obliczeniowym. Przyjęto 710 g dla tabletu bez fabrycznych kontrolerów i katalogowe 292 g dla Steam Controllera. Lenovo podaje jedynie przybliżoną masę zestawu z kontrolerami. Wkład sześciu części z pełnego PETG wynosi około **277 g**, w tym około 136 g kołyski i 125 g ramki z górną listwą. Pozostałe kilka gramów przypada na dwie modelowe stalowe osie.

Gęstości użyte w obliczeniach to 1,27 g/cm³ dla PETG i 7,85 g/cm³ dla stali. Wypełnienie i obrysy druku zmienią masę części. Dobór docelowych zawiasów, śruby i miękkie podkładki również wpłyną na wynik. [Źródła wymiarów i mas](references/README.md)

## Obciążenie nadgarstków

Przy otwarciu **105°** środek masy wypada około **58,5 mm za przyjętą linią podparcia dłoni**. Daje to **0,737 N·m łącznie na obie dłonie**. Bardziej pionowy ekran skraca to ramię. Poniższe wartości dotyczą nieruchomej konsoli z poziomą podstawą, podpartej wyłącznie dłońmi.

| Kąt otwarcia | Moment na obie dłonie | Moment od ciężaru klapy na parę zawiasów |
| --- | ---: | ---: |
| 0° · zamknięta | 0,380 N·m | 0,684 N·m |
| 90° · ekran pionowo | 0,569 N·m | 0,265 N·m |
| 105° · pozycja na renderach | 0,737 N·m | 0,433 N·m |
| 120° | 0,875 N·m | 0,571 N·m |
| 135° | 0,974 N·m | 0,671 N·m |

Model mnoży ciężar przez poziomą odległość środka masy od linii podparcia. Przyjęto ją 35 mm przed osią zawiasów, w stronę gracza. Chwyt, pochylenie podstawy i oparcie jej na kolanach zmieniają obciążenie. Komfort podczas gry wymaga próby fizycznej. [Pełne wyniki obliczeń](exports/reinforced/balance.csv)

## Miejsce na dłonie

Boczne wsporniki kończą się przed główną częścią chwytu. Dwa okna pod spustami dają próbnikowi Ø20 mm od 3,54 do 3,78 mm zapasu na badanych pionowych torach. Proste dojście od zawiasu nadal koliduje z zabudową. Pełny skok LT/RT i przejście palca na LB/RB wymagają przymiarki. [Analiza chwytu](docs/grip-access.md)

## Jak mocuje się urządzenia?

Pad wsuwa się pod dwa tylne haki. Przedni element ustalają dwa kołki i zamyka jedna śruba radełkowana M3. Tablet wsuwa się od górnej krawędzi klapy, a wyjście zamyka listwa na dwóch śrubach radełkowanych. Każde urządzenie można wyjąć osobno. Model pada ma do 3,5 mm ruchu od pozycji nominalnej do pierwszego kontaktu w jednym kierunku. Dopasowanie miękkich podkładek i próba z obciążnikiem są potrzebne przed grą. [Instrukcja montażu, okucia i wyniki weryfikacji](docs/mounting.md)

## Stan prototypu

Przy zamknięciu minimalny odstęp klapy od kontrolera w neutralnym położeniu wynosi **6,04 mm**. Prześwit pomiędzy kołyską a obudową pada wynosi **1,42 mm**. Do sprawdzenia na prototypie pozostają pełny ruch drążków i spustów, dostęp do tylnych przycisków, portów i wentylacji oraz ugięcie klapy pod naciskiem. Modelowe osie wymagają zastąpienia dobranymi zawiasami momentowymi z ogranicznikami. Pierwszą próbę nośności należy wykonać z obciążnikiem zastępującym tablet. [Prześwity CAD](exports/reinforced/clearance.csv) · [Raport testów](exports/validation.xml)

## Odtworzenie złożenia

Z katalogu repozytorium, z Pythonem 3.12 i plikiem Valve `SC_solid_stp_20260429.stp` pobranym z podanej rewizji:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock
PYTHONPATH=src .venv/bin/python -m deck_pro.fold /path/to/SC_solid_stp_20260429.stp exports/reinforced
PYTHONPATH=src .venv/bin/python -m deck_pro.beam_section > exports/reinforced/section.csv
.venv/bin/python -m pytest -q --junitxml=exports/validation.xml
```

Oryginalny kod projektu jest dostępny na licencji Apache-2.0. Model obudowy Steam Controllera pochodzi od Valve Corporation. Złożenie zawierające ten model i rendery podlegają CC BY-NC-SA 4.0. [Repozytorium CAD Valve](https://gitlab.steamos.cloud/SteamHardware/SteamController/-/tree/e10919b4b86249817aaca1160aa136ef5622c533) · [Warunki Valve](references/Valve-license.txt) · [Licencja kodu](LICENSE)
