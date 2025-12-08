from collections import defaultdict, deque
import sys
import threading

def main():
    matrix = []
    while True:
        try:
            matrix.append(input())
        except:
            break

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    inbound = lambda i, col: 0 <= i < len(matrix) and 0 <= col < len(matrix[0])
    visited = set()
    neighbors = defaultdict(int)

    queue = deque()
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == '@':
                count = 0
                for diri, dirj in directions:
                    if inbound(i + diri, j + dirj) and matrix[i + diri][j + dirj] == '@':
                        count += 1
                if count < 4:
                    visited.add((i, j))
                    queue.append((i, j))
                else:
                    neighbors[(i, j)] = count
    while queue:
        i, j = queue.popleft()
        for diri, dirj in directions:
            newi, newj = i + diri, j + dirj
            if inbound(newi, newj) and matrix[i + diri][j + dirj] == '@' and (newi, newj) not in visited:
                neighbors[(newi, newj)] -= 1
                if neighbors[(newi, newj)] < 4:
                    queue.append((newi, newj))
                    visited.add((newi, newj))

    print(len(visited))

if __name__ == '__main__':
    sys.setrecursionlimit(1 << 30)
    threading.stack_size(1 << 27)
    main_thread = threading.Thread(target=main)
    main_thread.start()
    main_thread.join()