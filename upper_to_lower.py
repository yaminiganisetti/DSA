def upper_to_lower(s):
    res=""
    for ch in s:
        if 'A'<=ch<='Z':
            res+=chr(ord(ch)+32)
        else:
            res+=ch
    return res
s="Hello World"
print(upper_to_lower(s))