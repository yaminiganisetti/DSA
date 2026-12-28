def read_t_testcases(t):
    for _ in range(t):
        a=int(input("1st:"))
        b=int(input("2nd:"))
        print(a+b)
t=int(input("Enter testcases:"))
print(read_t_testcases(t))