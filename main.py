a = int(input("Enter a number: "))

def fun(a):
    n = 4
    if a < 4:
        return False
    while n <= a:
        if a & 1 == 1:
            return False
        if n == a:
            return True
        n <<= 2

print(fun(a))