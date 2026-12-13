def s(x1, y1, x2, y2, x3, y3):
    a = ((x1-x2)**2+(y1-y2)**2)**0.5
    b = ((x3-x2)**2+(y3-y2)**2)**0.5
    c = ((x1-x3)**2+(y1-y3)**2)**0.5
    
    p = (a + b + c) / 2
    g = (p*(p-a)*(p-b)*(p-c))**0.5
    
    return g

x1, y1 = input().split()
x2, y2= input().split()
x3, y3 = input().split()

st = s(int(x1), int(y1), int(x2), int(y2), int(x3), int(y3))

print(st)