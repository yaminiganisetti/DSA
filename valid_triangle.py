def valid_triangle(a,b,c):
    if a+b>c and a+c>b and b+c>a:
        if a==b==c:
            return "Equilateral"
        elif a==b!=c or a==c!=b or b==c!=a:
            return "Isosceles"
        elif a!=b!=c:
            return "Scalene"
    else:
        return "Not a valid triangle"
a=3
b=3
c=3
print(valid_triangle(a,b,c))
