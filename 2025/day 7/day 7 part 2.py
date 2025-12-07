row = input()
col = row.index('S')

mat = [row]
while row:
    try:
        row  = input()
    except:
        break
    mat.append(row)


memo = {}
def backtrack(row, col):
    if row == len(mat):
        return 1
    
    if col == len(mat[0]) or col == -1:
        return 0

    if (row, col) not in memo:
        if mat[row][col] == '^':
            left = backtrack(row + 1, col - 1)
            right = backtrack(row + 1, col + 1)
            memo[(row, col)] = left + right
        else:
            memo[(row, col)] = backtrack(row + 1, col)
    
    return memo[(row, col)]

backtrack(0, col)
print(memo[(0, col)])

    
