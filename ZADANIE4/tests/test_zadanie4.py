import pytest

from ZADANIE4.zadanie4 import A, Baza, D, E


def test_d_przyjmuje_oba_argumenty():
    d = D(x=789, nazwa="d")
    assert (d.x, d.nazwa) == (789, "d")


def test_e_z_odwrotna_kolejnoscia_baz():
    e = E(x=1, nazwa="e")
    assert (e.x, e.nazwa) == (1, "e")


def test_a_samodzielnie():
    assert A(nazwa="a").nazwa == "a"


def test_baza_samodzielnie():
    assert Baza(x=5).x == 5


def test_nieznany_argument_zglasza_typeerror():
    with pytest.raises(TypeError):
        D(x=1, nazwa="d", kolor="zielony")


def test_mro_klasy_e():
    assert [k.__name__ for k in E.__mro__] == ["E", "C", "B", "Baza", "A", "object"]
