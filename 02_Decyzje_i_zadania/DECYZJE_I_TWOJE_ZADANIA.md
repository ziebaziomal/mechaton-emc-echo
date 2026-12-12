# DECYZJE + PODZIAŁ PRACY – EMC-Echo v3
*Obowiązuje od teraz. Źródło prawdy: `03_Koncepcja/KONCEPCJA_EMC.md` (v3).*

## Decyzje
1. **Przechodzimy na v3.** Historia „badamy tłumiki” zostaje. Zmieniają się czujniki: K1 Rogowski (sieć, niskie częstotliwości), K2 kondensator filtra (pojemność), K3/K4 kabel silnika (ekran), antena na pociąg.
2. **Trzy wskaźniki zamiast IL_proxy:** C_est (filtr), R_ekr = K4/K3 (ekran), M_SRK (zapas do limitów obwodów torowych).
3. **Nie twierdzimy, że wysokie częstotliwości zakłócają obwody torowe.** Niskie mierzy K1, wysokie dotyczą ekranu i emisji promieniowanej.
4. **Ekonomia = próg opłacalności dla 3 scenariuszy** (kary / naprawa przekształtnika / incydent SRK), a nie jedna liczba.
5. **Tramwaje:** dowód uniwersalności + tani pilot (5 wozów MPK). Zakłócenia zwrotnic to „ryzyko do zbadania”, nie fakt.
6. **Zakaz nowych modułów po 13:15.** Nowe pomysły idą do Parkingu.
7. **Prezentacja przerobiona na v3:** `04_Prezentacja/EMC_Echo_v3.pptx` (wykres demo: `demo_v3.png`). Każdy sprawdza i dopracowuje swoje slajdy.

---

## PODZIAŁ PRACY – 4 osoby
| Osoba | Rola | Slajdy | Mówi | Punkty, za które odpowiada |
|---|---|---|---|---|
| **Janek** | fizyka | 2, 5 | 1:20 | poprawność fizyczna 15, współodpowiedzialność za wykonalność 15 |
| **Łukasz** | technologie i architektura | 3, 4 | 1:15 | technologie 15, architektura 15 |
| **Staszek** | demo + research | 6 | 0:45 | dowód wykonalności, innowacyjność 10 |
| **Filip** | problem, walidacja, ekonomia, pytania do mentorów, zegar | 1, 7, 8 | 1:40 | walidacja i ryzyko 15, ekonomia 10, prezentacja 5 |
*Role i harmonogram po radzie: patrz `README.md` i `osoby/`. Filip = koordynator (zegar, spójność, składanie slajdów), Łukasz = lider techniczny (odpowiedzi na trudne pytania).*

### JANEK – fizyka (slajdy 2 i 5)
**Do zrobienia:**
- [ ] Przeczytać sekcje 1, 3 (tabela czujników + 3 wskaźniki) i 4 w KONCEPCJA_EMC.md.
- [ ] **Slajd 2:** „dwa tłumiki, dwa światy częstotliwości”: filtr LC (niskie → obwody torowe) i ekran (wysokie → promieniowanie). Schemat sieć → K1 → filtr (K2) → falownik → K3 → kabel → K4 → silnik. Do tego kontrprzykład teoretyczny y = a·s.
- [ ] **Slajd 5:** tabela S01–S10 według sekcji 4 (nowe wskaźniki: C_est, R_ekr, M_SRK) + „cisza ≠ zgodność” + wada partii.

**Gotowe, gdy** umiesz w 30 sekund odpowiedzieć:
1. Czemu Rogowski się nie nasyca? (brak rdzenia)
2. Czemu przez kondensator nie płynie prąd DC? (kondensator przepuszcza tylko prąd zmienny)
3. Czemu R_ekr nie zmienia się przy zmianie PWM? (K3 i K4 rosną razem)
4. Co zakłóca obwody torowe? (niskie częstotliwości, które mierzy K1)

**Nie robi:** kosztów ani kodu.

### ŁUKASZ – technologie i architektura (slajdy 3 i 4)
**Do zrobienia:**
- [ ] **Slajd 3:** tabela metod z sekcji 2. Dodać wiersz Rogowskiego i ICMU/LIM jako stan techniki („dziś tylko wyłączają”). Zostawić porównanie „dlaczego nie AI na surowym widmie”.
- [ ] **Slajd 4:** nowy schemat: K1 (1 na pojazd), K2/K3/K4 (na falownik), antena, TCMS przez diodę danych, komputer brzegowy, flota, raport w 4 stanach. Przykładowy komunikat z sekcji 3.
- [ ] Przygotować odpowiedzi: „czy to ingeruje w pojazd?” (pasywnie, tylko odczyt, osobny bezpiecznik, EN 50155 / EN 50121-3-2) i „gdzie fizycznie zapniecie K3?” (żyły za dławnicą w skrzyni falownika).

**Gotowe, gdy** schemat jest czytelny z 3 metrów, a każdy blok ma uzasadnienie.
**Nie robi:** wykresów ani ekonomii.

### STASZEK – demo + research (slajd 6)
**Do zrobienia:**
- [ ] **Research (30–40 min, nowy czat):** wkleić `KONCEPCJA_EMC.md` + `POLECENIE_RESEARCH_v3.md`. Wynik dać Filipowi. To odpowiedzi na otwarte pytania z sekcji 8.
- [ ] **Slajd 6:** wykres demo v3 na danych syntetycznych. Panele: (A) klasyczny fingerprint – fałszywy alarm przy zmianie PWM; (B) C_est filtra spada → „sprawdź filtr”; (C) R_ekr = K4/K3 skacze → „sprawdź ekran”. Skrypt przerobi Claude u Filipa, a Staszek go uruchamia i rozumie.
- [ ] Wykres zapasowy „flota i obcy nadajnik” (`04_Prezentacja/demo2_flota_otoczenie.png`): umieć go pokazać na pytanie o otoczenie.

**Gotowe, gdy** umiesz w 45 sekund opowiedzieć wykres i powiedzieć zdanie: „Dane syntetyczne pokazują zasadę, nie skuteczność.”
**Nie robi:** slajdów innych osób.

### FILIP – problem, walidacja, ekonomia, mentorzy (slajdy 1, 7 i 8)
**Do zrobienia:**
- [ ] **Slajd 1:** dopisać zdanie-klucz o dwóch tłumikach (sekcja na górze koncepcji). Analogia z tłumikiem zostaje.
- [ ] **Slajd 7:** walidacja z sekcji 5. Laboratorium = wymienne kondensatory + nacięty ekran; jazda testowa z pomiarem referencyjnym; pilot na 5 tramwajach.
- [ ] **Slajd 8:** tabela kosztów (≈ 45–65 tys. zł/pojazd) + **tabela progu opłacalności 3×3** z sekcji 6 + drugi strumień (mapa EMC, ping w zajezdni).
- [ ] **13:15, mentorzy EC:** pytania z `PRZYGOTOWANIE_DO_OBRONY.md` (część 3) + 2 nowe:
  - „Czy pomiar pojemności kondensatora filtra z jego prądu i sumy prądów kabla silnika z ekranem to sensowny monitoring?”
  - „Czy w waszych pojazdach monitor prądów zakłóceń (ICMU/LIM) udostępnia dane do TCMS?”
- [ ] Zapisać odpowiedzi mentorów w Brudnopisie i wpisać najważniejszą na slajd 8 („wg EC Engineering…”).

**Gotowe, gdy** umiesz powiedzieć slajdy 1, 7 i 8 w 1:40 ze stoperem.

---

## Jak się łączymy, żeby każdy nie gadał sam z AI
- **Jedna prezentacja w Google Slides.** Każdy edytuje tylko swoje slajdy, a wersję końcową składa jedna osoba.
- **Brudnopis w Google Docs:** Pytania · Decyzje · Parking. Decyzja z AI, której nie ma w Brudnopisie, nie istnieje.
- Każdy czat z AI zaczyna się od wklejenia `KONCEPCJA_EMC.md` + „jestem X, robię slajd Y”.
- **Zmiana fizyki albo liczb tylko po synchronizacji.**

## Scenariusz Filipa (v3)
**Slajd 1 (~35 s):** „Wyobraźcie sobie samochód: robi się głośniej i nie wiadomo, czy kierowca dodał gazu, czy przerdzewiał tłumik. W pociągu falownik to silnik, który robi elektryczny hałas, a tłumiki są dwa: filtr, który chroni urządzenia sterowania ruchem, i ekran kabla, który chroni otoczenie. Dzisiejsze systemy reagują dopiero wtedy, gdy jest za głośno, i wyłączają napęd. My codziennie sprawdzamy, ile jeszcze każdy tłumik potrafi, i mówimy serwisowi, który wymienić. Nie słuchamy hałasu. Badamy tłumiki.”

**Slajd 7 (~30 s):** „Sprawdzamy to w krokach: model, laboratorium z celowo słabszym kondensatorem i naciętym ekranem, jazda testowa z pomiarem referencyjnym przy torze, a na końcu pilot na pięciu tramwajach. Liczymy, ile usterek łapiemy, jak szybko i ile jest fałszywych alarmów. Nasz limit to jeden na flotę w miesiącu. Danych syntetycznych nie traktujemy jako dowodu.”

**Slajd 8 (~35 s):** „Zestaw na pociąg to około 45–65 tysięcy złotych i dwa, trzy dni montażu przy przeglądzie. Czy się opłaca? Pokazujemy uczciwie: przy drobnych karach za odwołane kursy nie. Przy unikniętej naprawie falownika wystarczą około cztery zdarzenia w pięć lat, a przy incydencie w sterowaniu ruchem jedno. Dlatego zaczynamy od taniego pilota w tramwajach, a dodatkowo dane z floty dają mapę zakłóceń sieci dla zarządcy torów.”
