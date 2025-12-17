from functools import reduce
from modules import main, showParameters, processData, display, display_global, process_name, process_name_ex

if __name__ == "__main__":
    main()

    showParameters(10)

    print("Invoking showParameters with both parameters:")
    print("Named parameters:")
    showParameters(y=100, x=20)

    print("\nInvoking processData with multiple arguments:")
    processData(1, 2, 3, 4, key1="value1", key2="value2")

    def add(a, b): return a+b

    print("\nLambda function to add two numbers:")
    result = add(5, 7)
    print("Result of add(5, 7):", result)

    print("\nDemonstrating variable scope with display function:")
    display()

    print("\nDemonstrating access to global variable with display_global function:")
    display_global()

    print("\nDemonstrating error handling with handleError function:")

    result = process_name("John", 123)
    print("Result of process_name:", result)

    try:
        result = process_name("Jane", "Doe")  # This should work fine
        print("Result of process_name:", result)
    except TypeError as e:
        print("Caught an error with Type Safety:", e)

    try:
        result = process_name_ex("Alice", 10)  # This should raise a TypeError
        print("Result of process_name_ex:", result)
    except TypeError as e:
        print("Caught an error with Enhanced Type Safety:", e)

    s = [1, 2, 3, "4", "5", "6"]
    int_typed_s = list(map(int, s))
    print("Mapped list with int types:", int_typed_s)

    def double(x):
        return x * 2

    def add_two_numbers(x, y):
        return x + y

    doubled_s = list(map(double, int_typed_s))
    print("Doubled values:", doubled_s)

    processed_result = reduce(add_two_numbers, doubled_s)
    print("Reduced result (sum of doubled values):", processed_result)

    def check_if_value_above_10(value):
        return value >= 10

    filtered_result = list(filter(check_if_value_above_10, doubled_s))
    print("Filtered values (above 10):", filtered_result)