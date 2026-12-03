import functools


def pamiec(func):
    # tu kod: słownik wyników

    @functools.wraps(func)
    def wrapper(*args):
        pass  # tu kod

    return wrapper


@pamiec
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print([fibonacci(i) for i in range(10)])
    print(fibonacci(100))
