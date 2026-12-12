# Adnotacje – historia decyzji i stan wiedzy
*Po co ten plik: żeby każdy wiedział, skąd wzięła się obecna wersja i czego jeszcze nie wiemy. Czytasz raz.*

## Historia wersji (12.12.2026)
| Wersja | Pomysł | Dlaczego odrzucona / zmieniona |
|---|---|---|
| **v1 „EMC-Watch”** (rano) | 7+ czujników, fuzja wszystkiego | „wszystko i nic” – ten sam błąd, przez który przegraliśmy w Warszawie |
| **v2 „wersja skuteczna”** | 3 cęgi: prąd HF przed i za filtrem (IL_proxy) + ekran S4/S2 + antena | (1) cęgów na „+ i −” po stronie sieci nie da się zapiąć w EZT 3 kV, bo minus wraca przez osie; (2) pasmo MHz **nie** zakłóca obwodów torowych; (3) ekran bez czujnika napięcia był często niejednoznaczny |
| **v3 (AKTUALNA, ZAMROŻONA)** | dwa tłumiki i dwa światy częstotliwości: K1 Rogowski (zapas do normy SRK), K2 kondensator filtra (zdrowie filtra), K3/K4 kabel silnika (zdrowie ekranu), antena, TCMS tylko do odczytu, zamrożona baza + trend, flota, autotest | fizycznie poprawna, każdy czujnik da się zamontować, historia „badamy tłumiki” bez zmian |

## Skąd wiemy, że v3 ma sens
- Rada 4 ekspertów (inżynier EMC, dyrektor utrzymania, sceptyczny juror, strateg) przy v2 → poprawka kierunku, normalizacji ekranu i uczciwa ekonomia.
- 3 niezależne raporty AI (research) → znaleźliśmy dziury v2, z których powstała v3.
- Rada 5 doradców przy v3 (kontrarianin, pierwsze zasady, ekspansjonista, outsider, wykonawca) → werdykt niżej.

## Werdykt rady przy v3 (skrót)
**Zgoda:** pomysł jest mocny, bo jest **wąski i sprawdzalny**. Wygrać można, jeśli v3 nie rozrośnie się z powrotem w v1. Najwięcej punktów (60/100) dają fizyka, walidacja, ryzyka i scenariusze, a nie innowacja (10).
**Co poprawiliśmy od razu:**
- ludzkie nazwy wskaźników na slajdach („zdrowie filtra”, „zdrowie ekranu”, „zapas do normy”),
- pozycjonowanie „EMC z jednorazowego certyfikatu → codzienny pomiar przez całe życie pojazdu”,
- zdanie zamykające „Nie czekamy, aż tłumik zawiedzie – widzimy, że się zużywa”,
- odpowiedź o tolerancji kondensatorów (porównujemy z własną bazą pojazdu),
- 3 priorytetowe pytania do mentorów.

**Spór:** czy demo przenieść na początek prezentacji (outsider: „to jedyny slajd, który pokazuje wartość”) czy zostawić kolejność (wykonawca: „zamrażamy, zero przebudowy”). **Decyzja:** kolejność zostaje, ale Filip na slajdzie 1 zapowiada: „za chwilę pokażemy, jak zwykły system robi fałszywy alarm, a nasz nie”.
**Role:** Filip = koordynator (zegar, spójność, składanie), Łukasz = lider techniczny (Q&A). Janek recenzuje fizykę wszystkich slajdów i pomaga przy walidacji.
**Ryzyka do pilnowania:** ciągłe zmiany koncepcji, niezrozumienie v3 przez zespół, przegadane slajdy, odpowiadanie na pytania „przez AI”.

## Co jest pewne, a co szacunkiem
| Oznaczenie | Znaczenie | Przykłady |
|---|---|---|
| **P** | ze źródła (raporty AI podawały źródła; ręcznie nie sprawdzaliśmy wszystkich) | kary 257–2317 zł za odwołany pociąg; opłata UTK 7000 zł; limit 50 Hz 1,2 A; ERA do 19,755 kHz; ceny COTS czujników; patenty US6321170 i US6393344 wygasłe |
| **Ś** | nasz szacunek | 45–65 tys. zł na pojazd; 300 tys. zł integracji; 400 tys. zł za naprawę przekształtnika |
| **B** | brak źródła / do potwierdzenia | koszt incydentu SRK (~1,5 mln zł to hipoteza); dostęp do napięcia DC-link; zakłócenia zwrotnic przez tramwaje (brak udokumentowanych przypadków) |
| **SYNTETYCZNE** | wymyślone dane do ilustracji | oba wykresy demo – **nigdy nie mówimy, że to dowód skuteczności** |

## Otwarte pytania (research Staszka + mentorzy)
1. Skąd napięcie do liczenia zdrowia filtra (czujnik DC-link falownika?)
2. Dostęp do żył kabla za dławnicą (K3) i średnica kabla (K4)
3. Izolacja cewki Rogowskiego przy 3 kV
4. Realny koszt naprawy przekształtnika i incydentu SRK
5. Czy monitory ICMU/LIM udostępniają dane do TCMS

## Zasady źródeł na slajdach
- Nie cytujemy materiału mentorskiego (`..._03_Materialy_referencyjne.pdf`). Kontrprzykład y = a·s nazywamy „teoretycznym”.
- Każda liczba na slajdzie ma źródło albo dopisek „założenie” lub „dane syntetyczne”.
