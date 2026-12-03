x = "GLOBAL x"


def outer():
    x = "OUTER x"

    def inner_local():
        x = "INNER x"
        return x

    def inner_enclosing():
        # tu kod: deklaracja nazwy x
        x += " + E"

    def inner_global():
        # tu kod: deklaracja nazwy x
        x += " + G"

    print("L:", inner_local())
    inner_enclosing()
    inner_global()
    return x


if __name__ == "__main__":
    print("G przed:", x)
    print("E po:", outer())
    print("G po:", x)
