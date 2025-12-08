matrix = []
while True:
    try:
        matrix.append(input())
    except:
        break

directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
inbound = lambda row, col: 0 <= row < len(matrix) and 0 <= col < len(matrix[0])
answer = 0
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == '@':
            count = 0
            for diri, dirj in directions:
                if inbound(i + diri, j + dirj) and matrix[i + diri][j + dirj] == '@':
                    count += 1
            if count < 4:
                answer += 1

print(answer)


