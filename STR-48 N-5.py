def min_num(a1, a2, a3):
    if a1 < a2:
        a = a1
    else:
        a = a2
        
    if a > a3:
        a = a3
        
    return a
    
def max_num(a1, a2, a3):
    if a1 > a2:
        a = a1
    else:
        a = a2
        
    if a < a3:
        a = a3
        
    return a

a1 = int(input())
a2 = int(input())
a3 = int(input())

min_ch = min_num(a1,a2,a3)
max_ch = max_num(a1,a2,a3)

print(min_ch + max_ch)