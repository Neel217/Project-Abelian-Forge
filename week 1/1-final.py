import math

# Q2
# Divide Function Returns list of quotient and remainder(a)
def divide(a, b):
    x = abs(a)
    y = abs(b)
    q = x // y
    r = x % y
    print(f"{a} = {b} * {q} + {r}")
    return [q, r]

# Euclid's GCD Algorithm
# 
def euclid_gcd(a, b):
    steps = 0 # for calculating the steps taken to find the gcd
    a = abs(a)
    b = abs(b)
    prod = abs(a*b) # product of a and b for lcm calculation

    if a < b: # swapping to keep a >= b
        a, b = b, a

    while b != 0:
        div = divide(a, b) # To get quotient and remainder
        steps += 1
        a = b
        b = div[1] # remainder

    gcd = a
    lcm = prod // gcd # lcm calculation using gcd
    return [gcd, steps, lcm] # returns gcd, steps and lcm


# Q3

# Extended Euclid's Algorithm
def ext_gcd(a, b):

    if a == 0 and b == 0:
        return [0, 0, 0]

    r0 = abs(a)
    r1 = abs(b)

    x0, x1 = 1, 0
    y0, y1 = 0, 1

    while r1 != 0:

        div = divide(r0, r1)
        q = div[0]
        r = div[1]

        r0, r1 = r1, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1

    if a < 0:
        x0 = -x0

    if b < 0:
        y0 = -y0

    return [r0, x0, y0]
