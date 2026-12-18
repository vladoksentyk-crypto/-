from functools import wraps


def h1(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"<h1>{result}</h1>"

    return wrapper
