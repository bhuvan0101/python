from multipledispatch import dispatch
@dispatch(int, int)
def add(a, b):
    return a + b

@dispatch(float, float)
def add(a, b):
    return a + b

@dispatch(str, str)
def add(a, b):
    return a + " " + b

@dispatch(int, str)
def add(a, b):
    return str(a) + " " + b

print(add(10, 20))
print(add(3.5, 2.5))      
print(add("Hello", "World"))
print(add(100, "Days"))
print()
