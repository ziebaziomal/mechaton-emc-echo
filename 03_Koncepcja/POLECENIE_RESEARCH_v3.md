# Polecenie do nowego czatu: research do wersji v3 (skopiuj wszystko poniżej linii)
*Limit czasu: 30–40 minut. Research ma odpowiedzieć na 5 konkretnych pytań, a nie robić nowego projektu.*

---

Jesteśmy zespołem na hackathonie Mechaton AGH 2026, zadanie „Railway EMC Fingerprint”: koncepcja pokładowego monitoringu emisji EMC pojazdu szynowego (kolej 3 kV DC, tramwaj 600/750 V DC). Wklejam naszą koncepcję (KONCEPCJA_EMC.md) i weryfikację (WERYFIKACJA_RAPORTOW_v3.md).

Przechodzimy na wersję v3 z 4 kanałami na falownik (K1 jest 1 na pojazd):
- K1: cewka Rogowskiego na prądzie sieciowym (przewód +, 25 Hz–50 kHz) – powiązanie z limitami SRK,
- K2: przekładnik na gałęzi kondensatora filtra wejściowego LC → estymacja pojemności C = I_C/(dU/dt) i rezonansu filtra,
- K3: HFCT na samych 3 żyłach kabla silnika (bez ekranu, za dławnicą w skrzyni falownika) = źródło prądu wspólnego; K4: HFCT na całym kablu (3 fazy + ekran) przy silniku → R_ekr = K4/K3 rośnie przy degradacji ekranu/bondingu,
oraz TCMS read-only, zamrożona baza per tryb i pozycja, CUSUM, porównanie floty, autotest BITE, antena dachowa 1 na pociąg (emisja promieniowana i otoczenie).

NIE dodawaj nowych czujników ani modułów. Odpowiedz krótko, ze źródłami, i oznacz każdą informację jako P (pewne, źródło), Ś (szacunek) albo B (brak źródła), na 5 pytań:

1. **K2 – skąd wziąć dU/dt (tętnienia napięcia na kondensatorze filtra)?** Czy falowniki trakcyjne mają własny czujnik napięcia DC-link (np. przetwornik LEM) i czy jego dane są dostępne z odpowiednią częstotliwością? Jeśli nie, czy pojemność da się oszacować z samego prądu I_C, np. z przesunięcia rezonansu filtra LC w widmie I_C, bez pomiaru napięcia? Jak duży spadek C (%) jest typowym kryterium wymiany kondensatora (np. foliowego MPPF)?
2. **K3 – wykonalność:** typowa średnica wiązki kabla silnika trakcyjnego (3 fazy + ekran) w EZT i tramwaju; czy istnieją HFCT o takiej średnicy wewnętrznej; czy pomiar „sumy prądów kabla ekranowanego” jako wskaźnik skuteczności ekranu jest opisany w literaturze (np. pomiar prądu ekranu, impedancja transferowa)?
3. **K1 – wykonalność:** czy cewka Rogowskiego na przewodzie + przy wejściu do pojazdu 3 kV DC to standardowe rozwiązanie (np. stanowiska Instytutu Kolejnictwa, monitory ICMU/LIM)? Jakie pasma i limity prądu zakłócającego obowiązują w PL (obwody torowe 50 Hz, SOT/EOC, EON) – potwierdź liczby: 1,2 A przy 50 Hz, ERA/ERTMS/033281 do 19,755 kHz.
4. **Pokrycie emisji promieniowanych:** zadanie wymaga emisji przewodzonych i promieniowanych. Czy K3/K4 (prąd HF w kablu/ekranie) + antena dachowa wystarczą, żeby uczciwie powiedzieć, że pokrywamy emisję promieniowaną z kabli, a czego nie pokrywamy?
5. **Ekonomia – koszt naprawy:** orientacyjny koszt wymiany kondensatorów filtra wejściowego i naprawy przekształtnika trakcyjnego w EZT/tramwaju (PL lub UE), oraz czy degradacja filtra wejściowego bywa przyczyną awarii przekształtnika (wtórne uszkodzenie).

Na końcu: (a) lista zmian do slajdów 2, 4, 5 i 8 (max 10 punktów), (b) 3 pytania jury, które ta wersja wywoła, z odpowiedziami w 2 zdaniach, (c) czego NIE wiemy i trzeba zapytać mentora z EC Engineering.
