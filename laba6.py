from functools import wraps

def h1(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"<h1>{result}</h1>"
    return wrapper


@h1
def greet(name):
    return f"Привіт, {name}!"


print(greet("Олена"))
# <h1>Привіт, Олена!</h1>
