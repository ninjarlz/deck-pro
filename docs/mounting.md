# Montaż pada i tabletu

## Steam Controller

1. Oprzyj podstawę i otwórz klapę do 105°. Wykręć środkową śrubę radełkowaną M3×22 i zdejmij przednią blokadę pionowo z kołków Ø5 mm.
2. Opuść pad między odsłonięte uchwyty kołyski, około 20 mm bliżej gracza i 5 mm powyżej pozycji końcowej. Przesuń go w stronę zawiasu i w dół, aż jego obudowa znajdzie się pod oboma hakami.
3. Wsuń blokadę na kołki i wkręć śrubę ręką w metalową wkładkę M3 w kołysce. Kołki ustalają blokadę poprzecznie, a śruba utrzymuje ją w gnieździe. Aby wyjąć pad, odwróć kolejność.

Sprawdzony tor demontażu przy 105° obejmuje podniesienie blokady o 65 mm, ruch pada o 20 mm w stronę gracza i 5 mm w górę, a potem pionowe wyjęcie. Minimalny próbkowany odstęp przy wysuwaniu spod haków wynosi 1,38 mm dla nominalnej powierzchni Valve. W zamkniętym mocowaniu pierwszy kontakt występuje po 3,5 mm ruchu na każdą stronę, po 1,75 mm w kierunku zawiasu, po 2,75 mm w stronę gracza oraz po 1,5–1,75 mm w pionie. Pierwszy kontakt przy osobnych obrotach wokół trzech osi wypada po 2–3°. Pomiary wykonano od pozycji nominalnej co 0,25 mm i 0,5°. Złożony ruch, odkształcenie i udar wymagają próby fizycznej. [Wyniki](../exports/reinforced/retention.csv)

## Lenovo Legion Go 2

1. Przy pierwszym montażu przykręć oba narożniki po stronie zawiasu czterema śrubami M3 do nagwintowanych otworów prowadzących Ø2,5 mm. Dobierz długość na maksymalnie 8 mm zazębienia. Osadź dwie nakrętki kwadratowe M3 (nominalnie 5,5 × 5,5 × 2,4 mm) w gniazdach ramki. Sprawdź, czy pozostają na miejscu po wyjęciu śrub.
2. Podeprzyj otwartą klapę. Wykręć dwie śruby radełkowane M3×25 i wyciągnij górną listwę wzdłuż płaszczyzny ekranu. Wsuń tablet bez kontrolerów Lenovo od góry aż do dolnych narożników.
3. Wprowadź oba występy listwy w gniazda i wkręć obie śruby ręką. Przy wyjmowaniu podtrzymuj tablet, zdejmij listwę i wysuń go tą samą drogą.

W CAD sprawdzono przejście obwiedni przez otwartą ramkę i zatrzymanie ruchu ku górze przez założoną listwę. Przy zamkniętej ramce wymuszone przesunięcie obwiedni o 4 mm w każdym z sześciu kierunków powoduje kontakt z ogranicznikiem. Model Lenovo bazuje na wymiarach katalogowych. Pierwszą przymiarkę wykonaj atrapą. Na rzeczywistym urządzeniu sprawdź krzywizny pleców, przyciski, wentylację i prześwit nad szkłem. Łby radełkowane, wkładka, nakrętki i miękkie podkładki wymagają dopasowania do wydruku.

## Luz i nośność

Wkładkę termiczną M3 do pada (około Ø4,6 × 5 mm) osadza się od spodu. Nominalny otwór wynosi Ø4,1 mm. Wydrukuj próbkę pod wybraną wkładkę. Dobierz przekładki TPU lub silikon na nieruchomych powierzchniach obudowy pada tak, aby usunąć wyczuwalny luz i zachować możliwość wyjęcia bez podważania. Powtórz próbę toru z przekładkami i docelowymi śrubami.

**Nośność i trwałość wydruku — UNVERIFIED.** Na atrapie o rzeczywistej masie zmierz ruch względem kołyski pod obciążeniem w sześciu kierunkach, a po serii wpięć sprawdź haki, rozwarstwienia, luz wkładki i odkręcanie śrub. Powtórz próbę osobno dla klapy i sprawdź, czy listwa pozostaje osadzona po obu stronach. CAD potwierdza położenie ograniczników. Dopuszczalne obciążenie, trwałość i siła potrzebna do wyjęcia pozostają do pomiaru.

Do odtworzenia analizy zamocowania pada zainstaluj dodatkowo pakiet `python-fcl==0.7.0.11` w środowisku projektu i wykonaj `PYTHONPATH=src .venv/bin/python analysis/controller_retention.py /path/to/SC_solid_stp_20260429.stp`. [Testy prowadzenia i blokowania](../tests/test_release.py)
