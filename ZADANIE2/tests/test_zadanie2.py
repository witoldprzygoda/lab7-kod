import pytest

import ZADANIE2.zadanie2 as zadanie


@pytest.fixture(autouse=True)
def x_modulu(monkeypatch):
    """Każdy test zaczyna od tej samej wartości x modułu; monkeypatch przywraca ją po teście."""
    monkeypatch.setattr(zadanie, "x", "GLOBAL x")


def test_outer_zwraca_x_zmienione_przez_inner_enclosing():
    assert zadanie.outer() == "OUTER x + E"


def test_inner_global_zmienia_x_modulu():
    zadanie.outer()
    assert zadanie.x == "GLOBAL x + G"


def test_kazde_wywolanie_outer_ma_wlasne_x():
    assert zadanie.outer() == "OUTER x + E"
    assert zadanie.outer() == "OUTER x + E"
    assert zadanie.x == "GLOBAL x + G + G"


def test_inner_local_ma_wlasne_x(capsys):
    zadanie.outer()
    assert capsys.readouterr().out == "L: INNER x\n"


def test_inner_enclosing_korzysta_z_x_funkcji_outer():
    assert "x" in zadanie.outer.__code__.co_cellvars
