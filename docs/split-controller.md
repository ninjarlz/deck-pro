# Dwie połówki Steam Controllera na szynach Legion Go 2

Najbardziej obiecujący prototyp to dwa uchwyty z zaczepami i zwalniaczami z kontrolerów Legion Go 2, połączone przewodem za tabletem. Oryginalna elektronika Valve nadal zgłaszałaby się do Steam jako jeden pad. Wykonalność przełożenia modułów do takich uchwytów pozostaje niepotwierdzona.

## Co wynika ze źródeł

Lenovo podaje szerokość 206 mm dla tabletu i 295,6 mm z kontrolerami oraz wymienia lewy i prawy przycisk zwalniający. To łącznie 89,6 mm dodatkowej szerokości. Model Valve ma 158,76 mm szerokości. Zachowanie całej tej szerokości po obu stronach tabletu dałoby orientacyjnie 365 mm przed uwzględnieniem zakładek i usunięcia środka pada. Pomiar profilu szyny, położenia rygla i powierzchni oporowych jest nadal potrzebny. [Specyfikacja Lenovo](https://psref.lenovo.com/syspool/Sys/PDF/Legion/Legion_Go_8ASP2/Legion_Go_8ASP2_Spec.pdf) · [Pomiary bryły Valve](../references/README.md)

Valve publikuje powierzchnię zewnętrzną oraz strefy ochronne anteny, drążków i złącza pucka. W nieoficjalnym projekcie SC26re opis sprzętu dla nRF52833 obejmuje osie obu drążków, oba spusty, przyciski i haptykę obu stron. To argument za zachowaniem wspólnej elektroniki. Opis połączeń logicznych nie określa kształtu PCB ani rozłączalności jej modułów. Nie potwierdzono zdjęciami wnętrza, które elementy można przenieść bez przelutowania. [CAD Valve](https://gitlab.steamos.cloud/SteamHardware/SteamController/-/tree/e10919b4b86249817aaca1160aa136ef5622c533) · [Opis elektroniki SC26re](https://github.com/mwdmwd/sc26re/blob/faf798f5602db719a5bb620bf0e2bf2bf9ffd159/app/boards/valve/steam_controller_ibex/steam_controller_ibex_nrf52833.dts)

## Próba rozstrzygająca

1. Na zapasowym padzie zinwentaryzować obie strony PCB, złącza i taśmy, wymiary modułów oraz pozycje czujników względem powierzchni chwytu. Jeżeli szeroka wspólna PCB niesie elementy obu stron bezpośrednio, rozważyć umieszczenie jej za tabletem albo opracowanie nowych płytek bocznych.
2. Przed drukiem uchwytów uruchomić komplet płyt na stole, rozsunięty na docelową szerokość. Sprawdzić oba trackpady, czucie chwytu, analogi, spusty, żyroskop i haptykę podczas jednoczesnej pracy. Przedłużenia przewodów mogą wpłynąć na sygnały i zasilanie.
3. Na atrapie przymierzyć lewy i prawy mechanizm dawcy z przyciskiem zwalniającym. Sprawdzić blokadę, luz przy skręcaniu uchwytów, drogę wysuwania, prowadzenie przewodu i kolizje z podpórką oraz wentylacją.
4. W pierwszej wersji pozostawić styki Lenovo odizolowane. Używać oryginalnego zasilania i łączności Valve. Zasilanie lub przesyłanie danych przez szyny wymaga osobnego potwierdzenia pinów, napięć i protokołu. Dwie samodzielne połówki bez połączenia między nimi wymagałyby dodatkowego projektu elektroniki, zasilania i synchronizacji.
