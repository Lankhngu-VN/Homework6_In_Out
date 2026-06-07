def row_with_min_sum(mat):
    min_sum = float('inf')
    min_row_index = -1
    for i, row in enumerate(mat):
        row_sum = sum(row)
        if row_sum < min_sum:
            min_sum = row_sum
            min_row_index = i
    return min_row_index
matrix = [[2, 3, 5], [1, 4, 2], [3, 2, 1]]
result = row_with_min_sum(matrix)
print(matrix[result])
print(result)

list1 = [5,3,7,9,1,3,3,7,2]
minval = min(list1)
mindex = list1.index(minval)

print(minval)
print(mindex)