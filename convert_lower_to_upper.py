def lower_to_upper(s):
    res=""
    for ch in s:
        if 'a'<=ch<='z':
            res+=chr(ord(ch)-32)
        else:
            res+=ch
    return res
s="Hello World"
print(lower_to_upper(s))