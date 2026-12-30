import cmath
def roots_equation(a,b,c):
    r1=(-b+(b**2-4*a*c))/2*a
    r2=(-b-(b**2-4*a*c))/2*a
    if r1.imag==0 and r1!=r2:
        return "real and different",r1,r2
    elif r1.imag==0 and r1==r2:
        return "real and equal",r1,r2
    else:
        return "imaginary"
a=1
b=-5
c=6
print(roots_equation(a,b,c))
