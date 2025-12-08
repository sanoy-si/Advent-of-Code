from collections import Counter, defaultdict
from math import sqrt
from heapq import heappop, heappush


points = []
while True:
    try:
        points.append(tuple([int(i) for i in input().split(',')]))
    except:
        break

class DSU:
    def __init__(self):
        self.parent = {point:point for point in points}
        self.size = defaultdict(lambda: 1)

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.size[root_i] < self.size[root_j]:
                root_i, root_j = root_j, root_i
            self.parent[root_j] = root_i
            self.size[root_i] += self.size[root_j]
            return True
        return False

dsu = DSU()
heap = []
n = len(points)
for i in range(n):
    for j in range(i + 1, n):
        if i == j:
            continue

        x1, y1, z1 = points[i]
        x2, y2, z2 = points[j]
        distance = sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2)
        heappush(heap, (distance, i, j))

for _ in range(1000):
    dist, i, j = heappop(heap)
    dsu.union(points[i], points[j])

sizes = [dsu.size[point] for point in points]
sizes.sort()
print(sorted(sizes)[-1] * sizes[-2] * sizes[-3])

