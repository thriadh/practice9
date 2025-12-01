def square(x):
    if not isinstance(x, (int, float)):
        raise TypeError("Input must be a number")
    return x * x


def greet(name):
    print(f"Hello, {name}!")
