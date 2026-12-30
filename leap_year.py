def leap(year):
    if (year%4==0) and (year%100!=0) or (year%400==0):
        return "Leap Year"
    else:
        return "Not a Leap Year"
year=2028
print(leap(year))