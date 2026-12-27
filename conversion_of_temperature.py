def conversion_of_temperature(c):
    kelvin=c+273.15
    Fahrenheit=c*1.80+32.00
    return kelvin,Fahrenheit
c=36.50
print(conversion_of_temperature(c))