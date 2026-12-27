def swap(a,b):
    temp=a
    a=b
    b=temp
    print(a,b)
a=5
b=9
print(swap(a,b))

#swap withput third variable
def swap_without_third(a,b):
    a=a+b
    b=a-b
    a=a-b
    print(a,b)
a=5
b=9
print(swap_without_third(a,b))