def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b if b != 0 else "Error"

def calculate(op1, op2, func):
    return func(op1, op2)
a= int(input("Enter first number : "))
b= int(input("Enter second number : "))

print(calculate(a, b, add))
print(calculate(a, b, sub))
print(calculate(a, b, mul))
print(calculate(a, b, div))