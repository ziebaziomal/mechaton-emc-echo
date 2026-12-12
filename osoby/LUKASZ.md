# ŁUKASZ – lider techniczny · slajdy 3, 4 · mówisz ~1:15
**Punkty, za które odpowiadasz:** rozpoznanie technologii 15 · architektura 15 · **najtrudniejsze pytania jury** (jesteś najmocniejszy technicznie). Nie składasz całości – robi to Filip.

## Przeczytaj
- `03_Koncepcja/KONCEPCJA_EMC.md`: sekcje 2, 3, 8, 11
- `02_Decyzje_i_zadania/PRZYGOTOWANIE_DO_OBRONY.md`: pytania 6–9 i wszystkie pozostałe (będziesz dopowiadał)

## Zadania
- [ ] **Slajd 3 (metody):** tabela musi porównywać min. 3 metody według kryteriów (co mierzy, mocne i słabe strony, stan techniki). Ewentualnie zmniejszyć liczbę kolumn i powiększyć czcionkę. Zostaje zdanie „dlaczego nie AI na surowym widmie” (57,6 GB/h vs MB/dobę).
- [ ] **Slajd 4 (architektura):** schemat ma być czytelny z 3 metrów. Wskaźniki nazwane po ludzku: zdrowie filtra / zdrowie ekranu / zapas do normy. CUSUM, BITE i dioda danych mogą zostać w małym tekście, a omawiasz je tylko na pytania.
- [ ] **13:15 mentorzy (z Filipem):** dopytać technicznie o K2 (napięcie DC-link), K3 (żyły za dławnicą), K1 (izolacja 3 kV) i o to, czy ICMU/LIM udostępniają dane do TCMS.
- [ ] Przygotować 2 odpowiedzi:
  - „czy to ingeruje w pojazd?”: pasywnie, tylko odczyt przez diodę danych, osobny bezpiecznik, EN 50155 / EN 50121-3-2 / IEC 61373;
  - „takie monitory już są?”: ICMU wyłącza napęd jak bezpiecznik, my pokazujemy trend tygodnie wcześniej plus ekran i bonding, których ICMU nie widzi; patenty wygasły.

## Liczby na pamięć
- **4 kanały na falownik** (K1 jest 1 na pojazd) + **1 antena na pociąg**; EZT z 2 falownikami = **7 czujników**
- dane: **57,6 GB/h** surowych (4 kan. × 2 MS/s × 16 bit) vs **~MB/dobę** cech
- **4 stany:** brak anomalii · podejrzenie · niejednoznaczny · awaria monitoringu
- przykład komunikatu: „Pojazd 3, falownik 2: pojemność filtra −12% od 30 dni, zapas do normy 50 Hz −4 dB → zmierz kondensatory na P2”
- czujniki COTS: HFCT **170–2600 USD**, komputer EN 50155 **od ~1500 USD**

## Czego NIE robisz
Wykresów, ekonomii ani składania całej prezentacji.
