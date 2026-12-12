# EMC-Echo v3 – AKTUALNA KONCEPCJA
**Zespół PAILAR (Filip, Janek, Łukasz, Staszek) · Mechaton AGH 2026 · „Railway EMC Fingerprint”**
> Wykresy = DANE SYNTETYCZNE. Ceny i rozmieszczenie czujników = założenia do weryfikacji. Oznaczenia: **P** = ze źródła, **Ś** = szacunek, **B** = brak źródła / do sprawdzenia.
> Wersja v3 zastępuje „wersję skuteczną” (v2). Różnice opisuje sekcja 9.

**Tagline:** *Nie słuchamy hałasu. Badamy tłumiki.*
**Zdanie-klucz:** *Filtr wejściowy chroni urządzenia sterowania ruchem przed niskimi częstotliwościami, a ekran kabla chroni otoczenie przed wysokimi. Mierzymy zdrowie obu tłumików i prąd, który naprawdę trafia do sieci.*

---

## 1. Problem (sekcja A zadania)
**Źródło:** falownik trakcyjny (IGBT, coraz częściej SiC) przełącza prąd z częstotliwością 0,5–10 kHz (P). Powstają dwa rodzaje zakłóceń:
- **niskie częstotliwości (do kilkudziesięciu kHz):** harmoniczne prądu pobieranego z sieci. Płyną szynami i mogą zakłócać **obwody torowe** (PL: 50 Hz, limit 1,2 A; obwody tonowe SOT/EOC ok. 1,5–3 kHz; limity ERA dla 3 kV DC do 19,755 kHz – P, do potwierdzenia w researchu) oraz liczniki osi;
- **wysokie częstotliwości (100 kHz – 30 MHz):** strome zbocza przełączania (dv/dt, SiC ok. 5× szybsze niż IGBT – P) wzbudzają prąd wspólny w kablu silnika. Kabel, ekran i obudowa działają wtedy jak antena, co daje **emisję promieniowaną**.

**Tłumiki (bariery):**
1. **filtr wejściowy LC** – trzyma niskie częstotliwości z dala od sieci i szyn;
2. **ekran kabla silnika + połączenia wyrównawcze (bonding)** – zawracają prąd wysokiej częstotliwości do falownika, zamiast puszczać go do konstrukcji i otoczenia.

**Jak się psują (po cichu, pociąg jeździ normalnie):** kondensatory filtra tracą pojemność i rośnie ich ESR; ekran pęka od drgań; bonding luzuje się i koroduje; po naprawie bywa źle zamocowana linka masowa; zmiana oprogramowania zmienia widmo źródła.
**Co NIE jest usterką:** obciążenie, tryb (napęd / hamowanie / wybieg), HVAC, prędkość, napięcie sieci, **miejsce na linii** (impedancja sieci zmienia się z pozycją pociągu, rezonanse 5–10 kHz – P), tunele, inne pociągi, nadajniki.

## 2. Porównanie metod (sekcja B)
| Metoda | Mierzy | Mocne strony | Słabe strony | Stan techniki |
|---|---|---|---|---|
| **Cewka Rogowskiego na prądzie sieciowym** | harmoniczne prądu do sieci (niskie częst.) | bez rdzenia, więc nie nasyca się prądem DC; mierzy dokładnie to, co zakłóca obwody torowe | wynik zależy od pozycji na linii | tak mierzy Instytut Kolejnictwa; monitory ICMU/ICM/LIM w taborze (P) – dziś tylko **wyłączają** napęd po przekroczeniu |
| **Przekładniki HFCT** (prąd wspólny, ekran) | prąd HF w kablach | zaciskowe, tanie, bez cięcia kabli | tylko lokalnie; na jednym przewodzie z prądem roboczym się nasycają | prąd CM jako wskaźnik starzenia – badania laboratoryjne (TU Wien, Oviedo) |
| **Sondy pola E/H** | pole bliskie przy obudowie | szczeliny obudów | czułe na montaż; pole bliskie ≠ pole w 10 m | – |
| **SDR + antena** | widmo RF otoczenia | emisja promieniowana, obce nadajniki, łuki pantografu | nie wskaże, który falownik; to nie odbiornik CISPR | Metro de Madrid, EP3667337 (status prawny B) |
| **Dane TCMS** | tryb, moment, prędkość, PWM, wersja SW, pozycja | kontekst prawie za darmo | nie widzi zakłóceń | standard monitoringu stanu |
| **Model / digital twin** | estymacja SPICE/FEM | analiza wrażliwości | wymaga geometrii i kalibracji | narzędzie offline |
| *AI na surowym widmie* | wszystko naraz | – | 57,6 GB/h, wynik „anomalia 0,93”, brak danych o awariach do uczenia | odrzucamy jako rdzeń, zostaje jako opcja |

**Wybór:** Rogowski + HFCT + TCMS + 1 antena na pociąg. Sondy E/H i model to opcje L2/L3.

## 3. Architektura (sekcja C)
### Czujniki – 4 kanały na falownik + 1 antena na pociąg
| Kanał | Czujnik | Gdzie | Pasmo | Co mierzy | Dlaczego się nie nasyca / da się zamontować |
|---|---|---|---|---|---|
| **K1** | cewka Rogowskiego | przewód „+” przy wejściu zasilania do skrzyni WN pojazdu | 25 Hz – 50 kHz | harmoniczne prądu sieciowego w pasmach obwodów torowych → **zapas do limitów SRK** | brak rdzenia magnetycznego; montaż na izolowanym kablu (koordynacja izolacji 3 kV – B) |
| **K2** | przekładnik / Rogowski | **gałąź kondensatora filtra wejściowego** | 25 Hz – 50 kHz | prąd kondensatora I_C → **pojemność filtra C** (µF) i rezonans filtra f₀ | przez kondensator płynie tylko prąd zmienny |
| **K3** | HFCT | **3 fazy kabla silnika BEZ ekranu**, przy wyjściu z falownika (za dławnicą, gdzie żyły wychodzą z ekranu) | 100 kHz – 30 MHz | prąd wspólny = **„ile hałasu produkuje źródło”** | prądy robocze 3 faz się znoszą |
| **K4** | HFCT (duża średnica, np. Ø ~100 mm – P dla COTS) | **cały kabel silnika: 3 fazy + ekran**, przy silniku | 100 kHz – 30 MHz | prąd, który **nie wrócił ekranem** | jak wyżej |
| **A** | antena + SDR | dach, 1 na pociąg | ok. 150 kHz – 300 MHz | emisja promieniowana i otoczenie | – |
| TCMS | brama jednokierunkowa (dioda danych) | – | – | tryb, moment, prędkość, U_sieci, PWM, wersja SW, pozycja (kolej: odometria + balisy; tramwaj: GPS / transpondery zwrotnic) | tylko odczyt |

### Trzy wskaźniki zdrowia
1. **Zdrowie filtra: C_est.**
   - Metoda preferowana: **C = I_C / (dU/dt)**, z napięciem z czujnika DC-link falownika, jeśli jest dostępne (B → research, pytanie 1).
   - Metoda zapasowa: z przesunięcia rezonansu f₀ = 1/(2π√(L·C)). Spadek C o 10% daje wzrost f₀ o ok. 5%. Rezonans zależy też od indukcyjności sieci, więc ta metoda potrzebuje bazy **per pozycja**.
2. **Zdrowie ekranu / bondingu: R_ekr = K4 / K3** (część prądu wspólnego, która nie wraca ekranem).
   - Gdy zmienia się źródło (PWM, obciążenie, dv/dt), K3 i K4 rosną razem, więc stosunek stoi.
   - Gdy ekran lub bonding się psuje, stosunek rośnie.
   - **Wskaźnik sam się normalizuje i nie potrzebuje czujnika napięcia** (w v2 było to słabym punktem).
3. **Zapas do limitów SRK: M_SRK** – K1 w pasmach obwodów torowych względem limitów (S-02 / ERA / CLC/TS 50238-2).
   - To jest to, co robi ICMU, tylko jako **trend** zamiast wyłącznika.
   - Spadek C_est przesuwa rezonans filtra i zmniejsza zapas. Wskaźniki 1 i 3 tłumaczą się nawzajem.

### Przetwarzanie (komputer brzegowy EN 50155, IEC 61373, sam spełnia EN 50121-3-2)
- pomiar migawkowy (bursty) zamiast ciągłego zapisu; zapisujemy **cechy (~MB/dobę)**, a surowe dane tylko w buforze przy zdarzeniu (dla porównania: 57,6 GB/h przy surowym zapisie);
- synchronizacja PTP; każda migawka ze znacznikiem trybu z TCMS i pozycji;
- **baza referencyjna per komórka:** tryb × moment × U_sieci × PWM × wersja SW (+ pozycja dla K1 i f₀); **zamrożona B₀** po przeglądzie lub pomiarze referencyjnym, wersjonowana; nowa wersja po naprawie lub zmianie SW;
- detekcja: odległość od komórki (Mahalanobis) + **CUSUM/EWMA względem B₀**, więc powolna degradacja nie zostaje „wchłonięta”;
- **porównanie floty** w tym samym miejscu i trybie: u wszystkich = otoczenie lub sieć, u jednego = pojazd;
- **BITE:** 1-zwojowe uzwojenie testowe na każdym przekładniku, test raz na dobę na postoju;
- **ping w zajezdni:** na postoju cęga iniekcyjna wprowadza znany sygnał na ekran, a K4/K3 mierzą odpowiedź. Znane źródło usuwa niejednoznaczność. Działa poza pasmami obwodów torowych i nie zakłóca ruchu.

### Wynik dla serwisu (4 stany)
✅ brak wykrytej anomalii · ⚠ podejrzenie anomalii · ❔ wynik niejednoznaczny · ❌ awaria monitoringu
Przykład: *„Pojazd 3, falownik 2: pojemność filtra −12% od 30 dni, zapas do limitu 50 Hz spadł o 4 dB, pewność średnia. Zmierz pojemność i ESR kondensatorów filtra na najbliższym P2.”* + wykres 30 dni. Zgłoszenie zamyka się wynikiem z serwisu, co pozwala liczyć skuteczność. **Alarm nie jest nakazem wycofania pojazdu.**
**Integracja:** TCMS tylko do odczytu; raporty przez istniejące łącze (4G / Wi-Fi w zajezdni) do systemu utrzymania (CMMS). System niczym nie steruje i nie wyświetla alarmów w kabinie. Pomiar pasywny, izolowany, osobny bezpiecznik.

## 4. Scenariusze i wykonalność (sekcja D)
| Scenariusz | Co widzi system | Wynik |
|---|---|---|
| S01 normalna praca, zmiana obciążenia | inna komórka bazy; C_est, R_ekr, M_SRK stałe | ✅ brak alarmu |
| S02 hamowanie, HVAC, zmiana PWM | PWM z TCMS → komórka; K3 i K4 rosną razem, R_ekr stały; harmoniczne K1 zgodne z nowym PWM | ✅ brak alarmu |
| S03 degradacja filtra | **C_est ↓** (f₀ ↑), M_SRK maleje | ⚠ podejrzenie: filtr |
| S04 ekran / bonding | **R_ekr ↑** przy stałym C_est | ⚠ podejrzenie: ekran / bonding |
| S05 obcy nadajnik, inny pociąg | antena ↑ bez korelacji z PWM; inny pociąg w pobliżu może wstrzyknąć harmoniczne do naszego filtra (K1, K2) → porównanie floty i czasu | ❔ otoczenie / niejednoznaczny |
| S06 tunel, zmiana infrastruktury | flaga pozycji; kanały przewodzone bez zmian, antena oznaczona jako niepewna | ❔ dla anteny, ✅ dla reszty |
| S07 awaria, dryft, nasycenie czujnika | BITE, kontrola zakresu, spójność z prądem z TCMS | ❌ awaria monitoringu |
| S08 powolna degradacja | CUSUM względem zamrożonej B₀ | ⚠ wykryte jako trend |
| S09 modernizacja, zmiana SW | nowa wersja bazy + okres uczenia | ✅ proceduralnie |
| S10 poza zasięgiem | łuk pantografu i urządzenia dachowe bez śladu w kablach, emisja > 300 MHz, usterka bez czujnika | ⛔ jawnie poza zakresem |

**Kontrprzykład teoretyczny:** czujnik y = a·s, emisja z = b·s. Jeśli zmieni się tylko droga do otoczenia (b: 1→2), y stoi, a emisja rośnie 2×. Dlatego mierzymy **każdy tłumik osobno** (stosunek przed/za barierą), a nie jeden poziom. To, czego żaden czujnik nie obejmuje, wpisujemy w S10.
**Wada wspólna całej partii:** flota jej nie złapie, więc bazę **typu** zamrażamy dopiero po pomiarze referencyjnym pierwszego pojazdu (laboratorium lub tor).
**Cisza ≠ zgodność z normą.** System nie zastępuje badań homologacyjnych.
**Poziomy:**
- **L1 (monitoring): wykonalne.**
- **L2 (który tłumik): wykonalne,** bo każdy wskaźnik dotyczy innej bariery.
- **L3 (ryzyko przekroczenia):** dla **przewodzonych w stronę SRK – realne po kalibracji**, bo K1 mierzy tę wielkość bezpośrednio. Dla promieniowanych – tylko wskaźnik ryzyka z niepewnością.

## 5. Walidacja (sekcja E)
1. **Model** (ngspice/Python): falownik + filtr LC + kabel z ekranem; C −10/20/30%, ekran ×2/×5, zmiana PWM, zakłócenie zewnętrzne, zablokowany czujnik → krzywe ROC, macierz rozróżnialności.
2. **Laboratorium:** falownik przemysłowy jako zastępnik, wymienne kondensatory, celowo nacięty ekran i poluzowany bonding + niezależny pomiar (LISN, odbiornik wg CISPR 16).
3. **Pojazd w zajezdni:** kontrolowane usterki pod nadzorem + ping iniekcyjny.
4. **Jazda testowa** z pomiarem referencyjnym (EN 50121-3-1, metoda EN 50728 dla prądów zakłócających) zsynchronizowanym z rejestratorem → kalibracja L3.
5. **Pilot:** 5 tramwajów (np. MPK Kraków) albo 1–2 EZT, 6–12 mies. w trybie cienia, test na pojazdach niewidzianych przy strojeniu.

**Miary:** czułość, odsetek niewykrytych zdarzeń, **fałszywe alarmy ≤ 1 „podejrzenie” na flotę na miesiąc** (założenie), czas detekcji, pokrycie komórek stanu, odsetek wyników niejednoznacznych; dla L3 błąd i przedziały niepewności. **Skuteczności nie wyznaczamy z danych syntetycznych.**
**Uniwersalne:** architektura, wskaźniki, algorytmy. **Per typ pojazdu:** punkty montażu, baza, progi.

## 6. Ekonomia (sekcja F) – założenia do weryfikacji z operatorem
| Pozycja (1 EZT, 2 falowniki: 1×K1, 2×K2, 2×K3, 2×K4 + antena) | Szacunek |
|---|---|
| czujniki (Rogowski + 6 HFCT/przekładników, COTS 170–2600 USD/szt. – P) | ~15–20 tys. zł |
| komputer brzegowy EN 50155 (od ~1500 USD – P) + SDR i antena | ~10–20 tys. zł |
| obudowy, okablowanie, kwalifikacja kolejowa | ~10–15 tys. zł (Ś) |
| montaż na P2/P3 (2–3 dni) | ~8 tys. zł (Ś) |
| **razem na pojazd** | **≈ 45–65 tys. zł** (dolna granica = COTS bez pełnej kwalifikacji) |
| integracja TCMS + dokumentacja + walidacja (raz na typ) | ~300 tys. zł (Ś) |
| utrzymanie | ~2 tys. zł/poj./rok (Ś) |
| opłata UTK za nowe zezwolenie po zmianie | 7000 zł (P, kolej) |

**Próg opłacalności** (flota 10 pojazdów, 5 lat, koszt całkowity ≈ 1,0 mln zł = CAPEX 0,85 + utrzymanie 0,10 + fałszywe alarmy 0,05).
Ile zdarzeń w 5 lat trzeba uniknąć, żeby wyjść na zero:
| Skuteczność → | 30% | 60% | 80% |
|---|---|---|---|
| A: odwołania i kary, ~50 tys. zł/zdarzenie (Ś; kara 257–2317 zł/pociąg – P) | 67 | 33 | 25 → **nie opłaca się** |
| B: naprawa przekształtnika + tydzień postoju, ~400 tys. zł (Ś) | 8 | **4** | 3 |
| C: incydent SRK z dochodzeniem, ~1,5 mln zł (hipoteza, B) | 2 | **1** | 1 |

**Wniosek:** system ma sens tam, gdzie degradacja filtra kończy się drogą naprawą przekształtnika albo incydentem SRK, a nie przy drobnych odwołaniach. Bez danych operatora nie deklarujemy ROI.
**Wartość dla operatora:** serwis filtra i ekranu według stanu, wcześniejsze ostrzeżenie niż ICMU (trend zamiast wyłączenia), kontrola EMC po każdej naprawie i zmianie SW, wskaźnik zdrowia tłumienia jako KPI floty.
**Drugi strumień (opcja, poza bilansem):** mapa zakłóceń sieci dla zarządcy infrastruktury (porównanie floty, ~0–5 tys. zł/poj./rok – Ś) oraz ping diagnostyczny przy wjeździe do zajezdni.

## 7. Kolej, metro, tramwaj
| | Kolej (EZT) | Tramwaj / metro |
|---|---|---|
| Zasilanie | 3 kV DC | 600–750 V DC |
| K1–K4 i antena | tak | tak (te same zasady) |
| Ofiary zakłóceń | obwody torowe, liczniki osi (P) | sterowniki zwrotnic, pętle sygnalizacji – **ryzyko do zbadania**, brak udokumentowanych przypadków w PL (B) |
| Pozycja | odometria + balisy | odometria + GPS / transpondery zwrotnic |
| Dopuszczenie | UTK: 4 mies. od kompletnego wniosku, 7000 zł (P) | ścieżka do potwierdzenia z operatorem (B), prawdopodobnie krótsza |

**Pilot:** 5 tramwajów (np. MPK Kraków ma 110 jednolitych Tango – P): montaż nocą, codziennie te same trasy, więc idealne porównanie floty. **Tramwaj to dowód uniwersalności i tani pilot, a nie drugi projekt.**

## 8. Otwarte pytania (research + mentorzy EC)
1. Skąd wziąć dU/dt do C_est (czujnik DC-link falownika?), czy wystarczy metoda f₀ (B)?
2. Czy da się poprowadzić K3 na żyłach za dławnicą w skrzyni falownika? Jaka jest średnica kabla dla K4 (B)?
3. Izolacja Rogowskiego K1 przy 3 kV, miejsce montażu w skrzyni WN (B).
4. Potwierdzenie limitów SRK w PL (S-02, SOT/EOC) i ERA 033281 (P z raportu AI, nie sprawdzone ręcznie).
5. Realny koszt naprawy filtra i przekształtnika oraz incydentu SRK (B).
6. Czy w TCMS są już dane z monitorów ICMU/LIM (prąd i napięcie filtra)? Jeśli tak, K1/K2 mogą częściowo być darmowe (B).

## 9. Czym v3 różni się od oryginału (v2 „wersja skuteczna”)
| | v2 (oryginał zespołu) | v3 (aktualna) | Dlaczego zmiana |
|---|---|---|---|
| Historia dla jury | „badamy tłumiki” | **bez zmian** | działała |
| Wskaźnik filtra | IL_proxy = stosunek prądów HF po obu stronach filtra (S2/S1) | **pojemność filtra C_est** z prądu kondensatora (K2) | S1 „+ i − razem” po stronie sieci jest w EZT fizycznie trudne (plus z dachu, minus przez osie); IL_proxy zależało od miejsca na linii |
| Powiązanie ze sterowaniem ruchem | twierdziliśmy, że chronimy SRK, mierząc 100 kHz–30 MHz | **K1: Rogowski 25 Hz–50 kHz** mierzy dokładnie to, co zakłóca obwody torowe | obwody torowe reagują na niskie częstotliwości; stara wersja tego nie mierzyła |
| Ekran | S4/S2, bez czujnika napięcia często „niejednoznaczny” | **R_ekr = K4/K3** (kabel z ekranem / same żyły) – sam się normalizuje | usuwa największą słabość v2 |
| Liczba czujników | 3 cęgi na falownik + antena | **4 kanały na falownik** (w EZT 7 czujników, bo K1 jest 1 na pojazd) + antena | +1 przekładnik w zamian za fizycznie poprawne wskaźniki |
| Pasma | tylko 100 kHz–30 MHz | **dwa światy:** niskie (K1, K2) i wysokie (K3, K4, antena) | zadanie wymaga przewodzonych i promieniowanych |
| L3 | tylko przewodzone po kalibracji | **przewodzone w stronę SRK – realne** (K1 mierzy je wprost) | mocniejsza wykonalność |
| Koszt incydentu | jedna liczba 400 tys. zł | **3 scenariusze + próg opłacalności** | 400 tys. zł nie miało źródła |
| Koszt na pojazd | ≈ 48 tys. zł | **≈ 45–65 tys. zł** | dodatkowe czujniki i kwalifikacja kolejowa |
| Tramwaje | „zakłócenia zwrotnic” jako pewnik | **ryzyko do zbadania w pilocie** | brak udokumentowanych przypadków |
| Bez zmian | zamrożona baza + CUSUM, flota, BITE, ping w zajezdni, 4 stany, TCMS read-only, uczciwe granice | | |

*(v1 „EMC-Watch” z rana miała 7+ czujników i ogólną fuzję. Odrzuciliśmy ją jako „wszystko i nic”.)*

## 10. Źródła
Instrukcja i materiały konkursu · patenty US6321170, US6393344 (oba wygasłe – P/Ś), EP3667337 (status B) · Saeed i in., Energies 17(2) 2024 · Rodriguez Montero i in., IEEE ECCE 2024 · Mariscotti, Energies 14(3) 2021 · Furman, Białoń, Problemy Kolejnictwa 187 (2020) · ERA/ERTMS/033281 v4.0 · rodziny norm EN 50121, EN 50238 / CLC/TS 50238-2, EN 50728, EN 50155, IEC 61373 (wydania do sprawdzenia) · ceny COTS: Megger, IPEC, Neousys · UTK (opłaty i terminy). Liczby z raportu AI oznaczone P nie były sprawdzane ręcznie.

## 11. Dopiski po radzie 5 doradców (v3 ZAMROŻONA – dalej tylko dopiski, żadnej v4)
- **Pozycjonowanie:** *EMC to dziś jednorazowy certyfikat przy homologacji, a my robimy z niego codzienny pomiar przez całe życie pojazdu.* Dane z homologacji/odbioru stają się bazą B₀. To także potencjalna usługa dla firm projektujących EMC.
- **Ludzkie nazwy wskaźników na slajdach:** „zdrowie filtra” (C_est, tłumik 1), „zdrowie ekranu” (K4/K3, tłumik 2), „zapas do normy SRK” (K1). Skróty CUSUM, BITE, dioda danych padają w odpowiedziach na pytania, a nie na slajdach.
- **Granica wykrywalności (pytanie jury „a tolerancja kondensatorów ±10–20%?”):** porównujemy pojazd z **jego własną bazą B₀**, a nie z wartością katalogową, więc rozrzut produkcyjny się znosi. Temperaturę (dostępna w TCMS) dodajemy do komórki stanu. W demo przy szumie ~1,2% wykrywamy spadek rzędu kilku procent. **Realny próg wykrywalności wyznaczy laboratorium** (krok 2 walidacji). Nie podajemy go jako faktu.
- **Zdanie zamykające:** *Nie czekamy, aż tłumik zawiedzie – widzimy, że się zużywa.*
- **Mentorzy o 13:15 – 3 pytania priorytetowe:** (1) dostęp do napięcia DC-link (dla zdrowia filtra), (2) dostęp do żył kabla za dławnicą i średnica kabla (dla K3/K4), (3) rząd wielkości kosztu naprawy przekształtnika / incydentu SRK. Do tego prośba o jedno zdanie: „czy ktoś dziś śledzi zdrowie filtrów i ekranów w eksploatacji?”, które może trafić na slajd jako cytat.
