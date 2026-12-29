def largest_of_three(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
a=4
b=34
c=21
print(largest_of_three(a,b,c))