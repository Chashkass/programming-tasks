import math
osnovanie1 = float(input())
osnovanie2 = float(input())
visota = float(input())
bokovaya_storona = math.sqrt(((osnovanie2 - osnovanie1) / 2)**2 + visota**2)
perimetr = osnovanie1 + osnovanie2 + 2 * bokovaya_storona
print(perimetr)
