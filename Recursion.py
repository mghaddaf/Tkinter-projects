""" def display_name(number):
    if number == 0: # base case
        return
    else:  # recursive case
        print("Ryan")
        display_name(number - 1)

display_name(50)
count = int(input("Choose a number: "))

def countdown(count):
    if count == 0:
        return
    else:
        print(count)
        countdown(count - 1)
        

countdown(count)

def countup(count):
    if count == 0:
        return
    else:
        countup(count - 1)
        print(count)
        
countup(count)


n = int(input("enter a number: "))
n2 = 0
n3 = 0

def sum(n, n2, n3):
    if n == n2:
        print(n3)
        return
    else:
        n2 = n2 + 1
        n3 = n3 + n2
        sum(n, n2, n3)
sum(n, n2, n3)

def sum2(n):
    if n == 0:
        return 1
    else:
        return n + sum2(n-1)

n2 = sum2(n)
print(n2)


def mul(n, n2, n3):
    if n == n2:
        print(n3)
        return 1
    else:
        n2 = n2 + 1
        n3 = n3 * n2
        mul(n, n2, n3)
mul(n, n2, n3)

def mul2(n):
    if n == 1:
        return 1
    else:
        return n * mul2(n-1)

n2 = mul2(n)
print(n2)

"""

b = int(input("enter a base: "))
p = int(input("enter a power: "))
num = 0

def pow(b, p):
    if p == 0:
        return 1
    else:
         return b * pow(b, p - 1)
endpow = pow(b, p)
print(endpow)