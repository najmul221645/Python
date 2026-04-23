def greet(name):
    return f"Hello, {name}!"

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    name = "World"
    print(greet(name))

    x = 5
    y = 7
    print(f"{x} + {y} = {add_numbers(x, y)}")