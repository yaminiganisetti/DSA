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

#using nested if
def largest_of_three(a,b,c):
    if a>=b:
        if a>=c:
            largest=a
        else:
            largest=c
    else:
        if b>=c:
            largest=b
        else:
            largest=c
    return largest
a=4
b=9
c=7
print(largest_of_three(a,b,c))