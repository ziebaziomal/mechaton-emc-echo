# STASZEK – demo + research · slajd 6 · mówisz ~0:45
**Punkty, za które odpowiadasz:** dowód wykonalności (demo to jedyny slajd, który pokazuje przewagę „na oko”) · wsparcie innowacyjności.

## Przeczytaj
- `03_Koncepcja/KONCEPCJA_EMC.md`: sekcje 3 (3 wskaźniki), 4, 8
- `02_Decyzje_i_zadania/PRZYGOTOWANIE_DO_OBRONY.md`: slajd 6 w części 1, pytania 10–11

## Zadania
- [ ] **Research (30–40 min, nowy czat z AI):** wkleić `03_Koncepcja/KONCEPCJA_EMC.md` + całą treść `03_Koncepcja/POLECENIE_RESEARCH_v3.md`. Wynik (krótki!) wkleić do Brudnopisu i dać Filipowi do 15:00.
- [ ] **Demo:** zrozumieć `04_Prezentacja/demo_v3.png`, 4 panele:
  - A: klasyczny fingerprint robi fałszywy alarm przy zmianie PWM,
  - B: zdrowie filtra spada dopiero przy degradacji, alarm po ~24 dniach,
  - C: zdrowie ekranu (K4/K3) skacze dopiero przy uszkodzeniu,
  - D: zapas do normy SRK maleje, więc ostrzegamy, zanim zadziała wyłącznik.
- [ ] (opcjonalnie) uruchomić skrypt: `python 05_Kod/demo_v3.py 04_Prezentacja` (potrzebne `numpy` i `matplotlib`)
- [ ] Wykres zapasowy `demo2_flota_otoczenie.png`: pokazać na pytanie „jak odróżnicie obcy nadajnik?” (u wszystkich = otoczenie, u jednego = usterka)
- [ ] Przećwiczyć omówienie w 45 sekund ze stoperem

## Twoje 45 sekund (szkic)
„Ten sam pociąg, trzy zdarzenia. Pierwsze to normalna zmiana pracy falownika: zwykły system, porównujący poziomy hałasu, od razu robi fałszywy alarm i świeci na czerwono do końca, więc serwis przestaje go słuchać. Nasze wskaźniki się wtedy nie ruszają. Drugie to powoli słabnący filtr: zdrowie filtra spada i po około trzech tygodniach mamy komunikat ‘zmierz kondensatory’. Trzecie to pęknięty ekran: skacze tylko wskaźnik ekranu. Na dole widać, że słabnący filtr zjada zapas do normy, więc ostrzegamy, zanim zadziała wyłącznik. Uczciwie: to dane syntetyczne, pokazują zasadę, a nie skuteczność.”

## Gotowy, gdy umiesz powiedzieć bez kartki
- „Dane syntetyczne pokazują zasadę, nie skuteczność. Skuteczność sprawdza plan walidacji ze slajdu 7.”
- „Zakłócenie widziane przez wszystkie pojazdy w tym samym miejscu to otoczenie. Odchylenie jednego pojazdu na całej trasie to jego usterka.”

## Czego NIE robisz
Slajdów innych osób. Nowych wykresów po 15:00.
