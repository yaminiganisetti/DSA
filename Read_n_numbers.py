def read_n_numbers(n):
    total=0
    for i in range(n):
        num=int(input())
        total+=num
    return total
n = int(input("enter number of elements:"))
print(read_n_numbers(n))