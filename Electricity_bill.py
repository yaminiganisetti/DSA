def electricity(u):
    if u>300:
        c=(100*1.50)+(100*2.50)+(100*4.00)+((u-300)*6.00)
    elif u>200:
        c=(100*1.50)+(100*2.50)+((u-200)*4.00)
    elif u>100:
        c=(100*1.50)+((u-100)*2.50)
    else:
        c=u*1.50
    return c
u=250
print(electricity(u))