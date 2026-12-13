# Przetwarzanie rozproszone – zadanie 2

Dwa niezależne serwisy HTTP komunikujące się przez REST i zwracające dane JSON. Serwis Produktów udostępnia dane produktów, a Serwis Magazynowy pobiera je i dodaje liczbę sztuk w magazynie.

## Wymagania

Python 3.10 lub nowszy. Projekt korzysta wyłącznie z biblioteki standardowej Pythona.

## Uruchomienie

Otwórz dwa terminale w katalogu projektu. W pierwszym wykonaj:

```powershell
python product_service.py
```

W drugim:

```powershell
python stock_service.py
```

Serwis Produktów działa na porcie 8001, a Serwis Magazynowy na 8002.

## Testowanie

W trzecim terminalu lub w Postmanie wykonaj żądania GET:

```powershell
curl.exe -i http://127.0.0.1:8002/stock/101
curl.exe -i http://127.0.0.1:8002/stock/999
```

Pierwsze żądanie zwraca HTTP 200 i dane monitora wraz ze stanem magazynowym (12 szt.). Drugie zwraca HTTP 404. Oba serwisy zapisują przebieg komunikacji w terminalach. Jeśli Serwis Produktów jest niedostępny, Serwis Magazynowy zwraca HTTP 503.

Zatrzymanie serwisów: Ctrl+C w każdym terminalu.
