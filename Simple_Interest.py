def simple_interest(p,t,r):
    SI=(p*t*r)/100
    A=p+SI
    return SI,A
p=10000
r=7.5
t=2
print(simple_interest(p,r,t))