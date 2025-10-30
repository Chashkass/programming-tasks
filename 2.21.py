import math
e = float(input())
f = float(input())
g = float(input())
h = float(input())
a = (e + f) / 3
b = abs(h**2 - g)
c = math.sqrt((g - h)**2 - 3 * math.sin(e))
print(a, b, c)
