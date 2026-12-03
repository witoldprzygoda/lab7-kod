class Baza:
    def __init__(self, x):
        super().__init__()
        self.x = x


class A:
    def __init__(self, nazwa):
        super().__init__(nazwa)
        self.nazwa = nazwa


class B(Baza):
    pass


class C(B):
    pass


class D(A, C, B, Baza):
    pass


class E(C, A):
    pass


if __name__ == "__main__":
    print(vars(D(x=789, nazwa="d")))
    print(vars(E(x=1, nazwa="e")))
