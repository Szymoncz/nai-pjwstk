Wpływ kerneli SVM na wyniki klasyfikacji

Autor: Szymon Czudowski

Accuracy na zbiorze testowym (cechy skalowane StandardScaler, ten sam podział danych, random_state=42):

Kernel	Parametry	Pima	Pingwiny
linear	C=1	0,721	1,000
poly	degree=3	0,753	0,957
rbf	gamma='scale'	0,753	1,000
rbf	gamma=10	0,649	0,870
sigmoid	domyślne	0,708	1,000

Wnioski:

Największy wpływ miał parametr gamma: rbf z gamma=10 dał najgorszy wynik na obu zbiorach. Duże gamma sprawia, że granica dopasowuje się do pojedynczych punktów (przeuczenie).
Na pingwinach klasy są dobrze rozdzielone, więc większość kerneli daje 100% i różnic prawie nie ma. Na Pima, gdzie klasy się przenikają, wyniki różnią się bardziej.
Na Pima kernele nieliniowe (poly, rbf) wypadły nieco lepiej niż linear, ale to różnica kilku rekordów przy jednym podziale danych.

Parametry dobrałem ręcznie, bez strojenia.