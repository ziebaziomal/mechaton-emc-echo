# Przygotowanie do obrony – EMC-Echo v3
*Prezentacja: `04_Prezentacja/EMC_Echo_v3.pptx` · fizyka: `03_Koncepcja/KONCEPCJA_EMC.md`*

---
## CZĘŚĆ 1: Slajdy wytłumaczone prostym językiem

### Slajd 1 – Problem (Filip)
**O co chodzi:** w pociągu i tramwaju falownik (elektronika sterująca silnikiem) robi elektryczny hałas. Hałas trzymają w ryzach dwa tłumiki:
- **filtr** chroni urządzenia sterowania ruchem przy torach,
- **ekran kabla** chroni otoczenie.

Tłumiki psują się po cichu. Dzisiejsze monitory tylko wyłączają napęd, gdy jest za głośno.
**Zapamiętaj:** *„Nie słuchamy hałasu. Badamy tłumiki.”*

### Slajd 2 – Fizyka (Janek)
**O co chodzi:** hałas ma dwa „światy”.
- **Niski** (buczenie, do 50 kHz) płynie szynami i może psuć obwody torowe.
  - K1, cewka na kablu z sieci, mierzy go wprost.
  - K2, czujnik na kondensatorze filtra, liczy, ile pojemności zostało w filtrze.
- **Wysoki** (piski, 100 kHz–30 MHz) płynie kablem silnika, a dobry ekran zawraca go do falownika.
  - K3 mierzy same żyły kabla (źródło), a K4 cały kabel razem z ekranem (to, co uciekło).
  - Gdy falownik pracuje mocniej, K3 i K4 rosną razem. Gdy ekran pęka, rośnie K4 względem K3.

**Zapamiętaj:** *„Każdy tłumik mierzymy osobno: filtr przez jego pojemność, ekran przez stosunek K4/K3.”*

### Slajd 3 – Metody (Łukasz)
**O co chodzi:** porównaliśmy 6 metod. Wybraliśmy cewkę Rogowskiego, cęgi prądowe, dane z komputera pociągu i antenę, bo są tanie, zapina się je bez cięcia kabli i dają wynik w µF i dB, a nie „anomalię 0,93”. Monitory zakłóceń w taborze już istnieją, ale tylko wyłączają napęd. Ich patenty wygasły, a my robimy z tej idei diagnostykę trendu.
**Zapamiętaj:** *„Fizyka zamiast czarnej skrzynki.”*

### Slajd 4 – Architektura (Łukasz)
**O co chodzi:**
- na każdym falowniku są 4 czujniki, na dachu 1 antena;
- z komputera pociągu tylko czytamy: dioda danych fizycznie nie pozwala nic do niego wysłać;
- mały komputer w pociągu liczy 3 wskaźniki zdrowia i porównuje je z wzorcem dla danego trybu jazdy i miejsca na trasie;
- serwer porównuje flotę;
- serwis dostaje jeden z 4 statusów i konkretne polecenie.

**Zapamiętaj:** *„2–3 dni montażu przy przeglądzie, zero ingerencji w bezpieczeństwo.”*

### Slajd 5 – Scenariusze i granice (Janek)
**O co chodzi:** dla każdej sytuacji z zadania pokazujemy, co powie system. Mówimy też, czego nie widzimy: łuku pantografu, urządzeń na dachu bez śladu w kablach i wady całej serii pojazdów.
**Zapamiętaj:** *„Cisza nie oznacza zgodności z normą.”*

### Slajd 6 – Demo (Staszek)
**O co chodzi:** ten sam pociąg przechodzi trzy zdarzenia. Zwykłe porównanie ze wzorcem (panel A) robi fałszywy alarm przy normalnej zmianie pracy falownika. Nasze wskaźniki wtedy stoją, a reagują dopiero:
- pojemność filtra (B) na słabnący filtr,
- stosunek K4/K3 (C) na pęknięty ekran,
- panel D pokazuje, że słabnący filtr „zjada” zapas do limitu obwodów torowych, więc ostrzegamy, zanim zadziała wyłącznik.

**Zapamiętaj:** *„Dane są syntetyczne: pokazują zasadę, a nie skuteczność.”*
**Zapas:** `demo2_flota_otoczenie.png`. Zakłócenie u wszystkich pojazdów w tym samym miejscu to otoczenie, a odchylenie jednego pojazdu na całej trasie to jego usterka.

### Slajd 7 – Walidacja (Filip)
**O co chodzi:** model → laboratorium z wymiennymi kondensatorami i naciętym ekranem → jazda testowa z pomiarem przy torze → pilot na 5 tramwajach. Liczymy skuteczność i fałszywe alarmy. Ryzyka podajemy wprost.
**Zapamiętaj:** *„Klocki są sprawdzone osobno, a nasze połączenie sprawdzimy jako pierwsi.”*

### Slajd 8 – Ekonomia (Filip)
**O co chodzi:** zestaw kosztuje około 45–65 tys. zł na pociąg. Tabela pokazuje, ile zdarzeń trzeba uniknąć, żeby system się zwrócił:
- przy drobnych karach za odwołane kursy – za dużo, więc się nie opłaca;
- przy naprawie falownika – około 4 zdarzeń w 5 lat;
- przy incydencie w sterowaniu ruchem – 1 zdarzenie.

Dlatego zaczynamy od taniego pilota w tramwajach.
**Zapamiętaj:** *„Nie obiecujemy zwrotu, tylko pokazujemy, kiedy się opłaca.”*

---
## CZĘŚĆ 2: Pytania jury i odpowiedzi (v3)

**Fizyka – Janek**
1. **„Obwody torowe pracują na niskich częstotliwościach. Po co wam MHz?”**
   Niskie mierzy K1 wprost, w pasmach obwodów torowych. MHz dotyczą drugiego tłumika, czyli ekranu i emisji promieniowanej, a tego nie mylimy z ochroną SRK.
2. **„Jak cęgi na kablu 3 kV się nie nasycą?”**
   K1 to cewka Rogowskiego bez rdzenia, więc prąd DC jej nie nasyca. Przez kondensator filtra (K2) płynie tylko prąd zmienny, a w K3 i K4 prądy robocze trzech faz się znoszą.
3. **„Skąd wiecie, że to ekran, a nie mocniejszy falownik?”**
   Mocniejszy falownik podnosi K3 i K4 razem, więc ich stosunek stoi. Pęknięty ekran puszcza więcej prądu poza ekran i stosunek K4/K3 rośnie, co widać na slajdzie 6.
4. **„Brak alarmu oznacza zgodność z normą?”**
   Nie. Wykrywamy zmiany względem zatwierdzonego wzorca, a nie zgodność, i nie zastępujemy homologacji.
5. **„Co z wadą całej serii pojazdów?”**
   Porównanie floty jej nie złapie, dlatego wzorzec typu zatwierdzamy po pomiarze referencyjnym pierwszego pojazdu.

**Technika – Łukasz**
6. **„Czy to może zakłócić pociąg?”**
   Nie. Pomiar jest pasywny i izolowany, a z TCMS tylko czytamy przez diodę danych. Sprzęt spełnia EN 50155 i EN 50121-3-2.
7. **„Skąd napięcie do liczenia pojemności filtra?”**
   Najlepiej z istniejącego czujnika napięcia falownika. Jeśli nie będzie dostępny, liczymy pojemność z przesunięcia rezonansu filtra, porównując ze wzorcem dla danego miejsca trasy. To jest w planie walidacji.
8. **„Takie monitory już są (ICMU). Po co wasz?”**
   ICMU wyłącza napęd po przekroczeniu limitu, czyli działa jak bezpiecznik. My pokazujemy trend tygodnie wcześniej i widzimy też ekran i bonding, których ICMU nie widzi.
9. **„Czemu nie AI?”**
   Nie ma danych o awariach, na których dałoby się ją uczyć, a do tego AI mówi „anomalia”, a nie „sprawdź kondensator”. AI zostaje opcją, jeśli pobije metodę prostą.

**Demo – Staszek**
10. **„Czy to zadziała na prawdziwych danych?”**
    Dane syntetyczne pokazują zasadę, a skuteczność sprawdza plan walidacji ze slajdu 7.
11. **„Jak odróżnicie obcy nadajnik od usterki?”**
    Zakłócenie u wszystkich pojazdów w tym samym miejscu to otoczenie, a odchylenie jednego pojazdu na całej trasie to usterka. Mamy na to wykres zapasowy.

**Walidacja i ekonomia – Filip**
12. **„Ile to kosztuje i kiedy się zwraca?”**
    Około 45–65 tys. zł na pociąg plus jednorazowa integracja. Zwraca się przy około 4 unikniętych naprawach falownika albo 1 incydencie w sterowaniu ruchem na 10 pojazdów w 5 lat.
13. **„Skąd koszt zdarzenia?”**
    Kary za odwołany pociąg to 257–2317 zł i to mamy ze źródeł. Koszty naprawy i incydentu to scenariusze, dlatego pokazujemy próg opłacalności, a nie jedną liczbę.
14. **„Ile fałszywych alarmów?”**
    Zakładamy limit najwyżej jednego podejrzenia na flotę na miesiąc. Każde zgłoszenie serwis zamyka wynikiem.
15. **„Co tu jest nowego?”**
    Każdy klocek osobno istnieje. Nowe jest to, że mierzymy zdrowie obu tłumików osobno i łączymy je z zapasem do limitu SRK, flotą i autotestem. Dzięki temu odróżniamy źródło od tłumika, pojazd od otoczenia i usterkę od awarii czujnika.

**Zasada:** gdy nie wiesz, mów: *„Tego nie sprawdziliśmy, to jest w planie walidacji.”*

---
## CZĘŚĆ 3: Pytania do mentorów z EC Engineering (przerwa od 13:15)
*Jeśli jest mało czasu, zadaj tylko pierwsze trzy. Zapisuj odpowiedzi: mogą trafić na slajd jako „wg EC Engineering”.*

**Filip**
1. „Nasz pomysł w 30 sekund: mierzymy pojemność filtra wejściowego, stosunek prądu kabla z ekranem do samych żył i prąd z sieci w pasmach obwodów torowych. Co w tym jest najsłabsze?”
2. „Ile realnie kosztuje operatora naprawa przekształtnika albo incydent z zakłóceniem sterowania ruchem przez EMC? Chodzi nam o rząd wielkości.”
3. „Co się najczęściej psuje w praktyce: kondensatory filtra, ekrany kabli, połączenia masowe?”

**Janek**
4. „Czy liczenie pojemności kondensatora filtra z jego prądu to realna metoda? Czy falownik ma czujnik napięcia, którego dane da się odczytać?”
5. „Jak w laboratorium najlepiej zasymulować uszkodzenie ekranu albo bondingu?”

**Łukasz**
6. „Czy da się zapiąć cęgi na samych żyłach kabla silnika za dławnicą w skrzyni falownika? Jaka jest typowa średnica całego kabla?”
7. „Czy monitor prądów zakłóceń (ICMU/LIM) w waszych pojazdach udostępnia dane do TCMS? Czy dostęp tylko do odczytu jest realny?”

**Staszek / Filip**
8. „Czy w tramwajach zakłócenia sterowników zwrotnic albo pętli to realny problem? Czy pilot na kilku tramwajach to dobry pierwszy krok?”
9. „Gdyby to był wasz projekt, co byście wycięli, a co dodali?”

**Po rozmowie:** 3 najważniejsze rzeczy idą do Brudnopisu. Filip decyduje, co trafia na slajdy (tylko poprawki, żadnych nowych modułów).
