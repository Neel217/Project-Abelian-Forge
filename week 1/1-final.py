import math
from turtle import st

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
