# JANEK – fizyka · slajdy 2, 5 · mówisz ~1:20
**Punkty, za które odpowiadasz:** poprawność fizyczna 15 · wykonalność 15 (razem ze Staszkiem) · recenzja fizyki na WSZYSTKICH slajdach · pomoc Filipowi przy walidacji (slajd 7).

## Przeczytaj
- `03_Koncepcja/KONCEPCJA_EMC.md`: sekcje 1, 3 (tabela czujników + 3 wskaźniki), 4, 11
- `03_Koncepcja/WERYFIKACJA_RAPORTOW_v3.md` (dlaczego nie v2)
- `02_Decyzje_i_zadania/PRZYGOTOWANIE_DO_OBRONY.md`: pytania 1–5

## Zadania
- [ ] **Slajd 2 „dwa tłumiki, dwa światy częstotliwości”**: sprawdzić schemat sieć → K1 → filtr (K2) → falownik → K3 → kabel → K4 → silnik. Skrócić tekst do ~20 słów na kolumnę, resztę mówisz.
- [ ] **Slajd 5**: tabela scenariuszy. Musi jawnie zawierać 6 obowiązkowych (normalna praca, zmiana obciążenia/trybu, degradacja filtra/ekranu, zmiana PWM, zakłócenie zewnętrzne, awaria czujnika) + granice (S10, wada partii, cisza ≠ zgodność).
- [ ] Przejrzeć slajdy 3, 4, 6 i 7 pod kątem błędów fizycznych i zgłosić autorom.
- [ ] Na mentorach (jeśli będzie okazja): „Jak w laboratorium najlepiej zasymulować uszkodzenie ekranu albo bondingu?”

## Gotowy, gdy w 30 sekund odpowiesz bez kartki
1. **Czemu Rogowski (K1) się nie nasyca?** Nie ma rdzenia magnetycznego.
2. **Czemu przez kondensator (K2) nie płynie prąd DC?** Kondensator przepuszcza tylko prąd zmienny.
3. **Czemu zdrowie ekranu (K4/K3) nie zmienia się przy zmianie PWM?** K3 (źródło) i K4 (to, co uciekło) rosną razem, a stosunek stoi.
4. **Co zakłóca obwody torowe?** Niskie częstotliwości prądu z sieci (PL 50 Hz, ERA do ~20 kHz). Mierzy je K1. MHz dotyczą ekranu i emisji promieniowanej.
5. **A tolerancja kondensatorów ±10–20%?** Porównujemy pojazd z jego własną bazą z odbioru, a nie z katalogiem, więc rozrzut się znosi. Temperaturę bierzemy z TCMS.

## Liczby na pamięć
- niskie: **25 Hz – 50 kHz** (K1, K2) · wysokie: **100 kHz – 30 MHz** (K3, K4) · antena do **~300 MHz**
- PL obwody torowe: **50 Hz, limit 1,2 A** · ERA dla 3 kV DC: do **19,755 kHz**
- SiC ma zbocza **~5× szybsze** niż IGBT, więc problem będzie rósł
- zasilanie: kolej **3 kV DC**, tramwaj **600–750 V DC**

## Czego NIE robisz
Kosztów ani kodu.
