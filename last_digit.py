def last_digit(n):
    n1=n%10
    n=n//10
    return n1,n
n=4729
print(last_digit(n))