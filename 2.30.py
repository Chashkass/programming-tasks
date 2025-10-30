import math
x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())
x3 = float(input())
y3 = float(input())
x4 = float(input())
y4 = float(input())
def triangle_area(x1, y1, x2, y2, x3, y3):
    a = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    b = math.sqrt((x3 - x2)**2 + (y3 - y2)**2)
    c = math.sqrt((x1 - x3)**2 + (y1 - y3)**2)
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))
ploshad1 = triangle_area(x1, y1, x2, y2, x3, y3)
ploshad2 = triangle_area(x1, y1, x3, y3, x4, y4)
ploshad = ploshad1 + ploshad2
print(ploshad)
