import math

a = float(input())
b = float(input())

arithmetic = (a + b) / 2
geometric = math.sqrt(a * b)
harmonic = (2 * a * b) / (a + b)
quadratic = math.sqrt((a ** 2 + b ** 2) / 2)

print(arithmetic)
print(geometric)
print(harmonic)
print(quadratic)