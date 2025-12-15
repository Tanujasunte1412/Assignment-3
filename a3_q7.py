def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
a= int(input("Enter number to find factorial : "))
print("Factorial :", factorial(a))

def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
m = int(input("Enter the base : "))
n = int(input("Enter the exp : "))


print("m power n :", power(m, n))
