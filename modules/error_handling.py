def process_name(firstName: str, lastName: str) -> str:
    """
    Docstring for process_name

    :param firstName: Description
    :type firstName: str
    :param lastName: Description
    :type lastName: str
    :return: Description
    :rtype: str
    """
    return f"{firstName} {lastName}"


def process_name_ex(firstName, lastName):
    if not isinstance(firstName, str) or \
            not isinstance(lastName, str):
        raise TypeError("Both firstName and lastName must be strings.")

    result = process_name(firstName, lastName)

    if not isinstance(result, str):
        raise TypeError("The return value must be a string.")

    return result
