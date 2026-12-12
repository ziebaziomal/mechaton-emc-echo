# EMC-Echo – zespół PAILAR · Mechaton AGH 2026
**Zadanie:** „Railway EMC Fingerprint” (EC Engineering) – koncepcja pokładowego monitoringu emisji EMC pojazdów szynowych.
**Hasło:** *Nie słuchamy hałasu. Badamy tłumiki.*

> **STATUS: koncepcja v3 ZAMROŻONA.** Od teraz żadnych nowych modułów ani „v4”. Zmiany wprowadzamy tylko po odpowiedziach mentorów, i to jako dopiski, a nie przebudowę.

## Zacznij tutaj (5 minut)
1. Otwórz **swój plik** w `osoby/`: [FILIP](osoby/FILIP.md) · [JANEK](osoby/JANEK.md) · [ŁUKASZ](osoby/LUKASZ.md) · [STASZEK](osoby/STASZEK.md)
2. Przeczytaj w [koncepcji](03_Koncepcja/KONCEPCJA_EMC.md) sekcje wskazane w swoim pliku.
3. Otwórz prezentację `04_Prezentacja/EMC_Echo_v3.pptx` (albo wersję w Google Slides od Filipa) i znajdź swoje slajdy.

## O co chodzi w 4 zdaniach
1. Falownik w pociągu i tramwaju robi elektryczny hałas.
2. Trzymają go w ryzach dwa **tłumiki**: **filtr wejściowy** (chroni urządzenia sterowania ruchem przed niskimi częstotliwościami) i **ekran kabla silnika** (chroni otoczenie przed wysokimi).
3. Tłumiki psują się po cichu, a dzisiejsze monitory tylko wyłączają napęd, gdy jest za głośno.
4. Codziennie mierzymy **zdrowie obu tłumików** i **zapas do normy**, więc serwis wie, co wymienić, zanim coś się stanie.

## Struktura repozytorium
| Ścieżka | Co to | Kto czyta |
|---|---|---|
| `README.md` | ten plik: start, zasady, harmonogram | wszyscy |
| `ADNOTACJE.md` | historia decyzji (v1 → v2 → v3), werdykt rady, co jest pewne, a co szacunkiem | wszyscy (raz) |
| `osoby/*.md` | **instrukcja dla każdego z nas**: slajdy, zadania, liczby na pamięć, pytania jury | każdy swój |
| `01_Zadanie/` | instrukcja uczestnika od organizatorów | wszyscy |
| `02_Decyzje_i_zadania/DECYZJE_I_TWOJE_ZADANIA.md` | lista decyzji + scenariusz wystąpienia Filipa | wszyscy |
| `02_Decyzje_i_zadania/PRZYGOTOWANIE_DO_OBRONY.md` | slajdy prostym językiem, **15 pytań jury z odpowiedziami**, pytania do mentorów | wszyscy przed próbą |
| `03_Koncepcja/KONCEPCJA_EMC.md` | **źródło prawdy** – pełna koncepcja v3 | wklejasz ją swojemu AI |
| `03_Koncepcja/WERYFIKACJA_RAPORTOW_v3.md` | dlaczego porzuciliśmy v2 | tło |
| `03_Koncepcja/POLECENIE_RESEARCH_v3.md` | gotowe polecenie na research | Staszek |
| `04_Prezentacja/EMC_Echo_v3.pptx` | **prezentacja do oddania (8 slajdów)** | wszyscy |
| `04_Prezentacja/demo_v3.png`, `demo2_flota_otoczenie.png` | wykres demo + zapasowy (dane syntetyczne) | Staszek |
| `05_Kod/*.py` | skrypty generujące wykresy | Staszek |

*Materiał mentorski (`Hackathon_EMC_03_...pdf`) celowo nie trafia do repo i nie cytujemy go na slajdach.*

## Kto co robi
| Osoba | Rola | Slajdy | Mówi |
|---|---|---|---|
| **Filip** | **koordynator:** zegar, spójność, składanie slajdów; problem, walidacja, ekonomia; pytania do mentorów | 1, 7, 8 | ~1:40 |
| **Janek** | fizyka + recenzent fizyki na wszystkich slajdach; współautor walidacji | 2, 5 | ~1:20 |
| **Łukasz** | **lider techniczny:** metody, architektura, najtrudniejsze pytania jury | 3, 4 | ~1:15 |
| **Staszek** | demo + research | 6 | ~0:45 |

## Harmonogram (do 18:15)
| Godz. | Co | Kto |
|---|---|---|
| teraz – 12:30 | każdy czyta swój plik w `osoby/` + sekcje koncepcji; Staszek odpala research | wszyscy |
| 12:30 | **test „opowiedz własnymi słowami”**: każdy w 1 min mówi, o czym są jego slajdy. Kto nie umie, nie idzie dalej, tylko pyta | prowadzi Filip |
| 12:30–13:15 | odchudzanie slajdów: max ~20 słów na blok, reszta idzie w mowę | każdy swoje |
| 13:15–15:00 | mentorzy EC: **Filip + Łukasz** zadają 3 priorytetowe pytania (sekcja 11 koncepcji); Janek i Staszek dopinają slajdy | – |
| 15:00–15:30 | decyzja: max **3 poprawki** po mentorach | wszyscy |
| 15:30–16:30 | wdrożenie poprawek, eksport PDF jako zapas | każdy swoje, Filip składa |
| **16:30** | **ZAMROŻENIE SLAJDÓW** (później tylko literówki) | – |
| 16:30–17:15 | próba 1 ze stoperem + poprawki mowy | wszyscy |
| 17:15–17:45 | próba 2 + losowe pytania jury z `PRZYGOTOWANIE_DO_OBRONY.md` | wszyscy |
| 17:45–18:15 | próba 3, PDF na pendrive, test rzutnika | wszyscy |

## Zasady pracy
1. **Jedno źródło prawdy:** `KONCEPCJA_EMC.md`. Każdy czat z AI zaczynasz od wklejenia tego pliku + „jestem X, robię slajd Y”.
2. **Każdy edytuje tylko swoje slajdy.** Wersję końcową składa Filip.
3. **Zmiana fizyki albo liczb tylko po synchronizacji**, nigdy na własną rękę.
4. **Brudnopis (Google Docs):** Pytania · Decyzje · Parking. Pomysły spoza zakresu idą do Parkingu.
5. Utknąłeś na ponad 15 minut? Mów na głos.
6. **Na pytania jury odpowiadamy sami, bez laptopa.** Każdy zna swoje liczby na pamięć (lista w pliku osoby).

## Jak pracować z tym repo (git)
```
git clone <link>            # pierwszy raz
git pull                    # przed pracą – pobierz najnowsze
git add . ; git commit -m "Janek: poprawiony slajd 2" ; git push
```
Jeśli git sprawia problem, edytujcie Google Slides, a Filip wrzuca wersję końcową do repo.
