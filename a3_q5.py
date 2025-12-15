def greet(name="Tanuja", msg="Welcome"):
    print(msg, name)

greet()

greet(name="IoT Student", msg="Hello")

def operation(a, b, func):
    return func(a, b)

def add(x, y):
    return x + y

print("Result:", operation(10, 5, add))
