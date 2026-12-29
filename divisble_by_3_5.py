def divisible_3_5(n):
    if n%3==0 and n%5==0:
        return "Yes"
    else:
        return "No"
n=30
print(divisible_3_5(n))