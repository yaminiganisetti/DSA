def vowel_constant(ch):
    if len(ch)==1 and ch.isalpha() and ch.lower() in "aeiou":
        return "Vowel"
    elif len(ch)==1 and ch.isalpha():
        return "Constant"
    else:
        return "Not a single character"
ch='y'
print(vowel_constant(ch))