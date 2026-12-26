# Lab. 7 – memoizacja, zasięgi nazw i MRO

Pliki początkowe zadań. Uzupełniamy pliki `zadanie1.py`, `zadanie2.py`, `zadanie3.py` i `zadanie4.py`; nazw funkcji, klas i metod oraz plików z katalogów `tests` nie zmieniamy.

| Zadanie | Plik | Temat |
|---|---|---|
| 1 | `ZADANIE1/zadanie1.py` | Dekorator `pamiec` |
| 2 | `ZADANIE2/zadanie2.py` | Zasięgi w funkcji `outer()` |
| 3 | `ZADANIE3/zadanie3.py` | Diament i `super()` |
| 4 | `ZADANIE4/zadanie4.py` | Kooperatywne `__init__` |

## Środowisko i testy

Polecenia wydajemy w katalogu głównym repozytorium.

```bash title="Terminal"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

W Windows środowisko aktywuje polecenie `.venv\Scripts\Activate.ps1`. Jedno zadanie sprawdza np. `python -m pytest ZADANIE1`.
