row = [int(i) for i in input().split()]
mat = [row]
while row:
    row = input().split()
    if row[0].isdigit():
        row = [int(i) for i in row]
        mat.append(row)
    else:
        mat.append(row)
        break
        

n, m = len(mat), len(mat[0])
transpose = list(zip(*mat))
total = 0
for row in transpose:
    if row[-1] == '*':
        current = 1
        for num in row[:-1]:
            current *= num
    
    else:
        current = sum(row[:-1])
    
    total += current

print(total)






