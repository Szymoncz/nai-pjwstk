# Sieci neuronowe - wyniki

Framework: Python + TensorFlow/Keras. Pełne logi są w katalogu `logs/`.
(Z logów zadań 2 i 3 usunięto tylko paski postępu pobierania danych.)

## 1. Cukrzyca (Pima): porównanie podejść
| Model | Accuracy (test) | Recall klasy "cukrzyca" |
|---|---|---|
| Sieć neuronowa (16-8) | 0.727 | 0.63 |
| Drzewo decyzyjne | 0.799 | 0.65 |
| SVM (rbf) | 0.753 | 0.61 |

Na tym zbiorze sieć wypadła najsłabiej. Zbiór jest mały (768 osób), a test ma tylko 154 osoby,
więc kilka odpowiedzi zmienia wynik o parę punktów procentowych.

Zrzut z porównaniem i przykładowymi wywołaniami (log: `logs/zad1_cukrzyca.log`):

![zad1](images/zad1-wywolanie.png)

## 2. Zwierzęta (CIFAR-10, 6 klas)
Accuracy 0.66 na teście (zgadywanie dałoby około 0.17). Pod koniec treningu accuracy na
danych treningowych wynosiło około 0.76, więc sieć jest lepsza na danych, które zna.

Macierz pomyłek:

![macierz](images/zad2_confusion_matrix.png)

Najlepiej rozpoznawane są koń (recall 0.77) i żaba (precision 0.86, F1 0.78).
Najtrudniejszy jest kot (precision 0.48): sieć często odpowiada "kot", gdy na zdjęciu
jest pies (289 z 1000) albo żaba (150 z 1000). Ptak ma najniższy recall (0.53) i bywa
brany za jelenia (159) lub kota (137).

Zrzut z metrykami i przykładowymi wywołaniami (log: `logs/zad2_zwierzeta.log`):

![zad2](images/zad2-wywolanie.png)

## 3. Ubrania (Fashion-MNIST): dwa rozmiary sieci
| Sieć | Warstwy ukryte | Parametry | Trening | Test |
|---|---|---|---|---|
| mała | 16 | 12 730 | 0.876 | 0.856 |
| duża | 256, 128 | 235 146 | 0.910 | 0.876 |

Duża sieć ma około 18 razy więcej parametrów, a na teście zyskuje tylko 2 punkty procentowe.
Różnica między treningiem a testem jest większa (3,4 pkt proc. wobec 2,0), czyli duża
sieć trochę bardziej dopasowuje się do danych treningowych.

Zrzut z porównaniem i przykładowymi wywołaniami (log: `logs/zad3_ubrania.log`):

![zad3](images/zad3-wywolanie.png)

## 4. Kółko i krzyżyk
5478 plansz wygenerowanych przez program. Sieć nie znała zasad, a na planszach testowych
(niewidzianych w treningu) osiągnęła accuracy 1.00 (recall klasy "wygrał O" 0.98).
Uwaga: 83% plansz to klasa "nikt", więc model odpowiadający zawsze "nikt" miałby 0.83.
Dlatego warto patrzeć na recall każdej klasy.

Zrzut z metrykami i przykładowymi planszami (log: `logs/zad4_kolko_krzyzyk.log`):

![zad4](images/zad4-wywolanie.png)