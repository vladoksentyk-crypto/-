from decorator import h1


@h1
def greet(name):
    return f"Привіт, {name}!"


print(greet("Олена"))
# <h1>Привіт, Олена!</h1>
