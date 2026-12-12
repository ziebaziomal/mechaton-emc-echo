# Weryfikacja raportów z 3 AI → propozycja EMC-Echo v3
*Dla Janka i Łukasza: przeczytajcie to i zdecydujcie (10 min) przed dalszą pracą nad slajdami.*

## Werdykt w skrócie
Oba raporty mają sens i znalazły **3 prawdziwe dziury** w obecnej wersji. Raport 2 proponuje jednak 8 czujników, czyli wraca do błędu z Warszawy („wszystko i nic”). **Bierzemy z nich tylko poprawki fizyki i ekonomii, a historia projektu zostaje ta sama: „badamy tłumiki”.**

## 3 dziury w obecnej wersji (prawdziwe – jury z EC może o nie zapytać)
| # | Problem | Kto znalazł | Waga |
|---|---|---|---|
| 1 | **Nasze pasmo 100 kHz–30 MHz to nie jest to, co psuje obwody torowe.** Obwody torowe zakłóca prąd sieciowy niskiej częstotliwości: 50 Hz w PL i do ok. 20 kHz w limitach ERA dla 3 kV DC. Na slajdach piszemy „mniej incydentów SRK (EN 50238)”, a nasz pomiar tego nie mierzy. | raport 1 | 🔴 krytyczna |
| 2 | **S1 (cęgi na + i − razem po stronie sieci) jest w EZT 3 kV fizycznie trudne.** Plus idzie z pantografu na dachu, a minus wraca przez szczotki na osiach. Przewody nie biegną razem. | raport 1 | 🔴 krytyczna |
| 3 | **IL_proxy = S2/S1 zależy od miejsca na trasie**, bo impedancja sieci zmienia się z pozycją pociągu (rezonanse 5–10 kHz). Mamy już porównanie floty w tym samym miejscu, ale sam wskaźnik jest przez to mniej „czysty”. | raport 1 | 🟡 średnia |
| 4 | Ekran S4/S2 bez czujnika napięcia jest często niejednoznaczny (wiedzieliśmy o tym). | raport 2 ma rozwiązanie | 🟡 średnia |
| 5 | Koszt incydentu 400 tys. zł nie ma źródła. Twarde dane: kara 257–2317 zł za odwołany pociąg, opłata UTK 7000 zł, naprawa P4 to 5–10 mln zł za jednostkę. | raport 1 | 🟡 średnia |
| 6 | Tramwaje: nie znaleziono żadnego udokumentowanego przypadku, w którym falownik zakłócił zwrotnicę. Nie możemy twierdzić, że to powszechny problem. | raport 1 | 🟢 łatwa poprawka |

## Proponowana wersja v3: dalej 3 czujniki na falownik, ale fizycznie poprawne
| Kanał | Gdzie | Co daje | Skąd |
|---|---|---|---|
| **K1 – cewka Rogowskiego na prądzie sieciowym** (tylko przewód +, pasmo 25 Hz–50 kHz) | wejście zasilania przy pantografie / skrzyni | **bezpośrednie powiązanie z limitami SRK** (50 Hz, pasma ERA do 20 kHz). Rogowski nie ma rdzenia, więc **nie nasyca się** prądem DC. Tak mierzy Instytut Kolejnictwa | raport 1 |
| **K2 – cęgi na gałęzi kondensatora filtra wejściowego** | skrzynia filtra | przez kondensator płynie tylko prąd zmienny, więc brak nasycenia. **C = I_C / (dU/dt) → pojemność filtra w µF** + przesunięcie rezonansu filtra. Konkretna wielkość serwisowa, **niezależna od miejsca na trasie** | raport 2 |
| **K3 – cęgi na całym kablu silnika (3 fazy + ekran razem)** | przy silniku | przy dobrym ekranie prąd zakłóceń wraca ekranem i suma ≈ 0. Gdy ekran lub bonding się psuje, prąd wraca inną drogą i **suma rośnie**. **Wskaźnik sam się normalizuje** (bez V_CM) | raport 2 |
| TCMS read-only, zamrożona baza per tryb (i per pozycja), CUSUM, porównanie floty, BITE / ping w zajezdni, 4 statusy | bez zmian | bez zmian | nasze |
| antena dachowa | **opcja** | otoczenie | nasze |

**Historia dla jury się nie zmienia:** „nie słuchamy hałasu, badamy tłumiki”. Zmienia się tylko to, że **mierzymy tłumiki tam, gdzie fizycznie da się to zrobić**:
- filtr → jego pojemność (K2),
- ekran → suma prądów w kablu (K3),
- a K1 łączy to z tym, co naprawdę zakłóca sterowanie ruchem.

**Nowe, mocne zdanie:** „Filtr wejściowy chroni obwody torowe przed niskimi częstotliwościami, a ekran chroni otoczenie przed wysokimi. Mierzymy zdrowie obu i prąd, który faktycznie trafia do sieci.”

## Ekonomia v3: zamiast jednej liczby 400 tys. zł – próg opłacalności dla 3 scenariuszy
Koszt 5 lat, flota 10 pojazdów ≈ 0,93 mln zł. Skuteczność 60%. **Ile zdarzeń w 5 lat musimy uniknąć, żeby wyjść na zero:**
| Scenariusz kosztu zdarzenia | Koszt | Próg |
|---|---|---|
| A: odwołania i kary (wyłączenie pojazdu na kilka dni) | ~50 tys. zł (Ś) | ~31 zdarzeń → **się nie opłaca** |
| B: naprawa przekształtnika + tydzień postoju | ~400 tys. zł (Ś) | **~4 zdarzenia** |
| C: incydent SRK z dochodzeniem | ~1,5 mln zł (hipoteza) | **~1 zdarzenie** |
Wniosek: system ma sens tam, gdzie degradacja filtra kończy się drogą naprawą przekształtnika albo incydentem SRK, a nie przy drobnych odwołaniach. To uczciwe i obronne.

## Co odrzucamy z raportu 2 i dlaczego
- 8 czujników (S1–S8), pętle H wewnątrz i na zewnątrz obudowy, czujnik temperatury jako osobny kanał, digital twin → **za dużo** (lekcja z Warszawy). Mogą pojawić się jedynie jako „opcja L2/L3”.
- ROI „zwrot po 7 latach” i kwoty w € → wymyślone, bez źródeł. Zostaje nasza uczciwa tabela.

## Uwaga o źródłach
Liczby w raporcie 1 (kary, ceny, opłaty UTK, ERA 033281) pochodzą z wyszukiwania AI, które podaje źródła. Nie sprawdzaliśmy ich ręcznie. Na slajdach oznaczamy: P = ze źródła, Ś = szacunek. Patenty US6321170 i US6393344 **wygasły**, więc pomysł monitora zakłóceń jest wolny do użycia.
