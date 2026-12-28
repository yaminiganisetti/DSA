def check_character(c):
    if 'a'<=c<='z':
        return 'lowercase'
    elif 'A'<=c<='Z':
        return 'uppercase'
    elif '0'<=c<='9':
        return 'Digit'
    else:
        return 'SpecialSymbol'
c="A"
print(check_character(c))

#alternative
def check_character(c):
    if c.islower():
        return "lowercase"
    elif c.isupper():
        return "uppercase"
    elif c.isdigit():
        return "Digit"
    else:
        return "SpecialSymbol"
c="A"
print(check_character(c))
