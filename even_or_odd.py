#Check even or odd using %, then using n & 1
def even_odd(n):
    if n%2==0:
        return "Even"
    else:
        return "Odd"
n=14
print(even_odd(n))

def even_odd(n):
    if (n&1==0):
        return "Even"
    else:
        return "Odd"
n=7
print(even_odd(n))