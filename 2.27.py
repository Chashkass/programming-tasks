import math
osn1 = float(input())
osn2 = float(input())
h = float(input())
bok_storona = math.sqrt(((osn2 - osn1) / 2)**2 + h**2)
perimetr = osn1 + osn2 + 2 * bok_storona
print(perimetr)
