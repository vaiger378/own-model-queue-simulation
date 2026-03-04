# Multi-Window Queue Simulation

## PL

### 📝 Przegląd
Projekt obejmuje symulację autorskiego modelu systemu kolejkowego z wieloma stanowiskami obsługi (multi-window service system).  
Model został zaprojektowany i zaimplementowany od podstaw w celu analizy procesu przybywania klientów oraz ich obsługi w określonym przedziale czasowym.

Implementacja zawiera:
- generowanie liczby klientów (rozkład Poissona),
- losowanie godzin przybycia w przedziale 9:00–17:00,
- generowanie czasu obsługi (rozkład normalny),
- symulację obsługi przy wielu stanowiskach,
- analizę statystyczną wyników,
- walidację poprawności danych,
- testy jednostkowe,
- wizualizację histogramów.


### 🧱 Założenia modelu
1. Liczba klientów generowana jest z rozkładu Poissona (średnio około 70 osób dziennie).
2. Klienci przychodzą losowo w przedziale godzinowym 9:00–17:00.
3. Czas obsługi ma rozkład normalny (ze zdefiniowaną średnią i odchyleniem standardowym).
4. Obsługa odbywa się równolegle przy określonej liczbie stanowisk.
5. Każdy klient trafia do pierwszego dostępnego stanowiska (najwcześniej zwalniającego się okienka).


### 🧮 Statystyki
Program oblicza podstawowe miary efektywności systemu:

- średni czas oczekiwania (w minutach),
- maksymalny czas oczekiwania,
- średni czas obsługi,
- maksymalny czas obsługi.

Wyniki zwracane są w postaci słownika dostępnego poprzez właściwość `stats` klasy `QueueResult`.


### 🧩 Struktura
```text
.
├── core.py
├── main.py
├── test.py
├── requirements.txt
├── README.md
├── .gitignore
├── service_histogram.png
└── waiting_histogram.png
```


### ⚙️ Architektura

1. core.py  
Zawiera główną logikę autorskiego modelu symulacyjnego:

- generowanie danych wejściowych (czasy przybycia i czasy obsługi),
- przetwarzanie kolejki dla wielu stanowisk,
- konwersję czasu dziesiętnego na minuty,
- walidację poprawności danych,
- obliczanie statystyk,
- generowanie histogramów.

Kluczowa klasa:

QueueResult  
- przechowuje komplet danych symulacyjnych,
- udostępnia statystyki poprzez właściwość `stats`,
- zawiera metodę `validate()` do sprawdzania spójności danych,
- umożliwia wypisanie pełnych danych symulacyjnych.

2. main.py  
Odpowiada za:
- uruchomienie symulacji,
- wyświetlenie statystyk,
- walidację wyników,
- prezentację pełnych danych,
- wygenerowanie histogramów.

3. test.py  
Zawiera testy jednostkowe sprawdzające:
- poprawność konwersji czasu dziesiętnego na minuty,
- poprawność obliczeń godzin i minut.


### ▶️ Uruchomienie

1. Instalacja zależności  
pip install -r requirements.txt

2. Uruchomienie symulacji  
python main.py


### 🧪 Testy

Uruchomienie testów:  
python test.py  

Testy obejmują:
- poprawność funkcji dec_to_time(),
- poprawność przeliczeń godzin i minut.


### 📊 Wyniki

Program wyświetla:

- informację o poprawności walidacji danych,
- podstawowe statystyki czasu oczekiwania i obsługi,
- pełne dane symulacyjne (czasy przybycia, oczekiwania, rozpoczęcia i zakończenia obsługi).

Dodatkowo generowane są dwa histogramy:
- histogram czasu oczekiwania,
- histogram czasu obsługi.

Przykładowe statystyki systemu

| Metric | Value |
|------|------|
| Validation | True |
| Average waiting time [minutes] | 25.32 |
| Maximum waiting time [minutes] | 63.00 |
| Average service time [minutes] | 19.01 |
| Maximum service time [minutes] | 29.00 |

Wyniki mogą się różnić przy każdym uruchomieniu symulacji, ponieważ dane generowane są losowo.

### 📈 Wizualizacja

Funkcja `plot_histograms()` generuje:

1. Histogram czasu oczekiwania  
   - Oś X – czas oczekiwania (minuty)  
   - Oś Y – liczba klientów  

2. Histogram czasu obsługi  
   - Oś X – czas obsługi (minuty)  
   - Oś Y – liczba klientów  

![Histogram czasu osbługi](service_histogram.png)
![Histogram czasów oczekiwania](waiting_histogram.png)


### 👥 Autorzy

Kamil Mędrek


## EN

### 📝 Overview
This project presents a simulation of an original multi-window queueing system model.  
The model was designed and implemented from scratch to analyze the process of customer arrivals and their service within a given time interval.

The implementation includes:
- generation of the number of customers (Poisson distribution),
- random generation of arrival times between 9:00–17:00,
- generation of service times (normal distribution),
- simulation of service at multiple service windows,
- statistical analysis of results,
- data validation,
- unit tests,
- visualization using histograms.


### 🧱 Model Assumptions
1. The number of customers is generated using a Poisson distribution (on average about 70 customers per day).
2. Customers arrive randomly between 9:00 and 17:00.
3. Service time follows a normal distribution (with a defined mean and standard deviation).
4. Service is performed simultaneously at a specified number of service windows.
5. Each customer is assigned to the first available service window (the earliest free window).


### 🧮 Statistics
The program computes basic system performance metrics:

- average waiting time (minutes),
- maximum waiting time,
- average service time,
- maximum service time.

The results are returned as a dictionary available through the `stats` property of the `QueueResult` class.


### 🧩 Structure
```text
.
├── core.py
├── main.py
├── test.py
├── requirements.txt
├── README.md
├── .gitignore
├── service_histogram.png
└── waiting_histogram.png
```


### ⚙️ Architecture

1. core.py  
Contains the main logic of the original simulation model:

- generating input data (arrival times and service times),
- processing the queue for multiple service windows,
- converting decimal time into minutes,
- validating data consistency,
- computing statistical measures,
- generating histograms.

Key class:

QueueResult  
- stores the complete simulation data,
- exposes statistics via the `stats` property,
- provides a `validate()` method to verify data consistency,
- allows printing all simulation data.

2. main.py  
Responsible for:
- running the simulation,
- displaying statistics,
- validating results,
- presenting full simulation data,
- generating histograms.

3. test.py  
Contains unit tests verifying:
- correctness of decimal time conversion to minutes,
- correctness of hour and minute calculations.


### ▶️ Running

1. Install dependencies  
pip install -r requirements.txt

2. Run the simulation  
python main.py


### 🧪 Tests

Run tests:  
python test.py  

Tests include:
- correctness of the `dec_to_time()` function,
- correctness of time conversions.


### 📊 Results

The program displays:

- validation status of the generated data,
- basic statistics of waiting and service times,
- full simulation data (arrival times, waiting times, service start times and end times).

Additionally, two histograms are generated:
- waiting time histogram,
- service time histogram.

Example system statistics:

| Metric | Value |
|------|------|
| Validation | True |
| Average waiting time [minutes] | 25.32 |
| Maximum waiting time [minutes] | 63.00 |
| Average service time [minutes] | 19.01 |
| Maximum service time [minutes] | 29.00 |

Results may vary between runs because the simulation uses randomly generated data.


### 📈 Visualization

The function `plot_histograms()` generates:

1. Waiting time histogram  
   - X-axis – waiting time (minutes)  
   - Y-axis – number of customers  

2. Service time histogram  
   - X-axis – service time (minutes)  
   - Y-axis – number of customers  

![Service time histogram](service_histogram.png)
![Waiting time histogram](waiting_histogram.png)


### 👥 Authors

Kamil Mędrek