import math
a = float(input())
b = float(input())
x = (a**2 + 25) / math.sqrt(b + a + b)
y = (abs(a) + 2 * math.sin(b)) / (5.5 * a)
print(x, y)
