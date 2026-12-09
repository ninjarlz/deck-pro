# Dostęp dłoni do kontrolera

**Wniosek projektowy:** końcówki uchwytów są dostępne z boków, ale boczne wsporniki zwężają miejsce wzdłuż chwytu na drodze do górnych przycisków. Model nie daje podstaw do zatwierdzenia wygodnej, powtarzalnej obsługi LB/RB i LT/RT. Poniższy wynik dotyczy złożenia STEP przy 105°, z padem Valve w pozycji neutralnej.

## Gdzie jest ciasno

Przecięto bryłę pada i całą resztę złożenia poziomymi promieniami w obu kierunkach X. Zmierzono odległość od najbardziej zewnętrznej powierzchni pada do pierwszej napotkanej części złożenia na tym samym promieniu. Oś Y rośnie od tylnej belki w stronę gracza. W obu połówkach uzyskano te same wartości w poniższych punktach.

| Pozycja Y [mm] | Wysokość Z [mm] | Szczelina po każdej stronie [mm] |
|---:|---:|---:|
| 95 | 25 | wolne do końca promienia |
| 80 | 25 | wolne do końca promienia |
| 70 | 25 | 6,26 |
| 60 | 25 | 9,48 |
| 50 | 25 | 12,87 |
| 40 | 25 | 16,46 |
| 30 | 40 | 16,39 |
| 22 | 40 | 21,74 |

Wolny promień wskazuje możliwość podejścia na tej wysokości. Do wygodnego owinięcia dłoni wokół chwytu potrzebna jest wolna objętość również nad i pod promieniem. Na przykład przy Y = 70, Z = 30 mm promień omija już wspornik, a 5 mm niżej szerokość szczeliny wynosi tylko 6,26 mm. Dla ilustracyjnego palca o grubości 20 mm w tym ostatnim przekroju brakuje 13,74 mm jeszcze przed dodaniem zapasu na ruch.

![Szerokość szczeliny w przekrojach](../exports/previews/grip-sections.png)

## Podejścia do okolic bumperów i spustów

Sprawdzono kulistą końcówkę o średnicy 16, 20 i 24 mm przesuwaną po prostym odcinku. To założenia do porównania, bez przypisania do percentyli dłoni. Dla podejścia od strony zawiasu cel wyznacza pierwsze przecięcie poziomego promienia z powierzchnią Valve, a dla podejścia od spodu pierwsze przecięcie pionowe. Środek kuli zatrzymuje się o promień przed tym punktem. Margines to najmniejsza odległość od osi odcinka do zabudowy minus promień kuli. Wynik ujemny oznacza kolizję wzdłuż podejścia. Nie wyznacza skoku przycisku ani wymaganej głębokości podcięcia konkretnego elementu.

Dla średnicy 20 mm i |X| = 54 mm margines przy podejściu od strony zawiasu wyniósł −2,47 mm na wysokości 40 mm oraz −8,27 mm na wysokości 46 mm. Od spodu, przy Y = 23 mm, margines wyniósł −7,25 mm. Wyniki odpowiadają sobie po obu stronach. Sprawdzono 16 prostych torów i trzy średnice, łącznie 48 przypadków. Wszystkie kolidują z zabudową. Celem jest neutralna powierzchnia w rejonie przycisków; plik Valve przedstawia jedną bryłę i nie identyfikuje ruchu poszczególnych klawiszy.

Chwyt skośny z palcem nad wspornikiem pozostaje możliwy. Do jego oceny potrzebna jest próba pełnego ugięcia palca, przejścia z bumpera na spust i wciśnięcia spustu do oporu, z kciukiem na drążku lub trackpadzie. Trzeba sprawdzić obie dłonie i chwyt z osobnymi palcami na bumperze i spuście. Przed wydrukiem całego zestawu wystarczy kołyska i rzeczywisty pad; pozycję klapy warto odwzorować lekkim szablonem przy 105°. Jeżeli palec lub kostka opierają się o boczną ściankę, pierwszym miejscem do przeprojektowania są końce wsporników w rejonie Y = 50–70 mm. Zmiana wymaga ponownego sprawdzenia sztywności i dostępu przy zawiasach.

[Przekroje obu stron](../exports/reinforced/grip_sections.csv) · [Tory próbników](../exports/reinforced/finger_paths.csv) · [Skrypt pomiarowy](../analysis/grip_access.py)

Aby odtworzyć oba pliki CSV z aktualnego STEP, uruchom z katalogu projektu `.venv/bin/python analysis/grip_access.py`.
