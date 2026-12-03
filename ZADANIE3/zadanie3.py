class A:
    def __new__(cls):
        print("A.__new__")
        return super().__new__(cls)

    def __init__(self):
        print("A.__init__")


class B(A):
    def __init__(self):
        print("B.__init__")
        A.__init__(self)


class C(A):
    def __init__(self):
        print("C.__init__")
        A.__init__(self)


class D(B, C):
    def __init__(self):
        print("D.__init__")
        B.__init__(self)
        C.__init__(self)


if __name__ == "__main__":
    print([k.__name__ for k in D.__mro__])
    d = D()
