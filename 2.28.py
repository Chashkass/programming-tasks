import math
osn1 = float(input())
osn2 = float(input())
ugol = float(input())
h = (osn2 - osn1) / 2 * math.tan(ugol)
ploshad = (osn1 + osn2) * h / 2
print(ploshad)
