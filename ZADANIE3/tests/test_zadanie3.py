from ZADANIE3.zadanie3 import A, B, C, D


def wypisane(capsys, klasa):
    """Wiersze wypisane podczas tworzenia obiektu klasy."""
    capsys.readouterr()
    klasa()
    return capsys.readouterr().out.split()


def test_mro_klasy_d():
    assert [k.__name__ for k in D.__mro__] == ["D", "B", "C", "A", "object"]


def test_d_inicjalizuje_kazda_klase_raz(capsys):
    assert wypisane(capsys, D) == ["A.__new__", "D.__init__", "B.__init__", "C.__init__", "A.__init__"]


def test_b_samodzielnie(capsys):
    assert wypisane(capsys, B) == ["A.__new__", "B.__init__", "A.__init__"]


def test_c_samodzielnie(capsys):
    assert wypisane(capsys, C) == ["A.__new__", "C.__init__", "A.__init__"]


def test_kazda_klasa_przekazuje_wywolanie_dalej_w_mro(capsys):
    class X(A):
        def __init__(self):
            print("X.__init__")
            super().__init__()

    class Y(D, X):
        pass

    assert [k.__name__ for k in Y.__mro__] == ["Y", "D", "B", "C", "X", "A", "object"]
    assert wypisane(capsys, Y) == ["A.__new__", "D.__init__", "B.__init__", "C.__init__", "X.__init__", "A.__init__"]
