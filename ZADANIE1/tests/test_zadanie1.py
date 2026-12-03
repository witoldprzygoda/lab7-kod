import sys

from ZADANIE1.zadanie1 import fibonacci, pamiec

LIMIT_WYWOLAN = 1000


def z_limitem(funkcja, n, limit=LIMIT_WYWOLAN):
    """Wywołuje funkcję; po przekroczeniu limitu wywołań przerywa, zamiast czekać na wynik."""
    licznik = [0]

    def profil(ramka, zdarzenie, argument):
        if zdarzenie == "call":
            licznik[0] += 1
            if licznik[0] > limit:
                raise AssertionError(f"ponad {limit} wywołań: wyniki nie są zapamiętywane")

    sys.setprofile(profil)
    try:
        return funkcja(n)
    finally:
        sys.setprofile(None)


def test_wartosci_ciagu():
    assert [fibonacci(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_duze_n_bez_czekania():
    assert z_limitem(fibonacci, 100) == 354224848179261915075


def test_kazdy_wynik_liczony_raz():
    obliczenia = []

    @pamiec
    def kwadrat(x):
        obliczenia.append(x)
        return x * x

    assert [kwadrat(3), kwadrat(3), kwadrat(4), kwadrat(3)] == [9, 9, 16, 9]
    assert obliczenia == [3, 4]


def test_rekurencja_przechodzi_przez_pamiec():
    obliczenia = []

    @pamiec
    def fib(n):
        obliczenia.append(n)
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert z_limitem(fib, 30) == 832040
    assert sorted(obliczenia) == list(range(31))


def test_kazda_funkcja_ma_wlasna_pamiec():
    @pamiec
    def podwoj(x):
        return 2 * x

    @pamiec
    def potroj(x):
        return 3 * x

    assert (podwoj(5), potroj(5)) == (10, 15)


def test_wynik_none_tez_jest_zapamietany():
    obliczenia = []

    @pamiec
    def zapisz(x):
        obliczenia.append(x)

    assert zapisz(1) is None
    assert zapisz(1) is None
    assert obliczenia == [1]


def test_wraps_zachowuje_nazwe_funkcji():
    assert fibonacci.__name__ == "fibonacci"
    assert fibonacci.__wrapped__.__name__ == "fibonacci"


def test_wyniki_w_slowniku_w_domknieciu():
    @pamiec
    def kwadrat(x):
        return x * x

    kwadrat(3)
    komorki = getattr(kwadrat, "__closure__", None) or ()
    slowniki = [k.cell_contents for k in komorki if isinstance(k.cell_contents, dict)]
    assert slowniki == [{(3,): 9}]
