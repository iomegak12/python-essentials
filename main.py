# Trying to Demonstrate Decorators in Python

def decorator(func):
    def wrapper():
        print("Before the function call.")
        result = func()
        print("After the function call.")
        return result

    return wrapper


@decorator
def greet():
    return "Hello!"


if __name__ == "__main__":
    print(greet())
