def quadrant(a,b):
    if a>0 and b>0:
        return "Quadrant1"
    elif a<0 and b>0:
        return "Quadrant2"
    elif a<0 and b<0:
        return "Qudrant3"
    elif a>0 and b<0:
        return "Quadrant4"
    elif a==0 and b==0:
        return "origin"
    elif a==0 and b!=0:
        return "on the y-axis"
    else:
        return "on x-axis"
a=5
b=-7
print(quadrant(a,b))