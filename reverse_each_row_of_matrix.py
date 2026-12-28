def reverse_each_row(matrix):
    for row in matrix:
        row.reverse()
    return matrix
matrix=[[1,2,6],[8,2,3]]
print(reverse_each_row(matrix))

def reverse_each_row(matrix):
    row=len(matrix)
    col=len(matrix[0])
    for row in matrix:
        left=0
        right=col-1
        while left<=right:
            row[left],row[right]=row[right],row[left]
            left+=1
            right-=1
    return matrix
matrix=[[1,2,6],[8,2,3]]
print(reverse_each_row(matrix))

