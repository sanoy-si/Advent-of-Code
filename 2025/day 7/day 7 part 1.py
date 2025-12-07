row = input()
col = row.index('S')

mat = [row]
while row:
    try:
        row  = input()
    except:
        break
    mat.append(row)


count = 0
visited = set()
def backtrack(row, col):
    global count
    if row == len(mat) or col == len(mat[0]) or col == -1 or (row, col) in visited:
        return

    visited.add((row, col))
    if mat[row][col] == '^':
        count += 1
    
        backtrack(row + 1, col - 1)
        backtrack(row + 1, col + 1)
    else:
        backtrack(row + 1, col)

backtrack(0, col)
print(count)

    
