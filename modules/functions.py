def showParameters(x, y=50):
    """
    Docstring for showParameters

    :param x: First Parameter
    :param y: Second Parameter with default value 50
    """
    print("x:", x)
    print("y:", y)


def processData(point1, point2, *args, **kwargs):
    """
    Docstring for processData

    :param point1: First Point
    :param point2: Second Point
    :param args: Additional positional arguments
    :param kwargs: Additional keyword arguments
    """
    print("point1:", point1)
    print("point2:", point2)
    print("Additional positional arguments (args):", args)
    print("Additional keyword arguments (kwargs):", kwargs)


x = 100


def display():
    global x # Accessing Global Variable

    print("Value of x from functions module:", x)

    x = 200 # Global Variable Reference
    y = 300 # Local variable

    print("Local x in display function:", x)
    print("Local y in display function:", y)


def display_global():
    print("Global x from functions module:", x)
