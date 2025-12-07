from bisect import bisect_left
line = [int(i) for i in input().split('-')]
ranges = [line]
while line:
    line = input()
    if line:
        line = [int(i) for i in line.split('-')]
        ranges.append(line)
    
ranges.sort()
merged_ranges = []
for left, right in ranges:
    if merged_ranges and merged_ranges[-1][1] >= left:
        merged_ranges[-1][1] = max(merged_ranges[-1][1], right)
    else:
        merged_ranges.append([left, right])


line = int(input())
count = 0
while line:
    idx = bisect_left(merged_ranges, line, key=lambda x: x[0])
    if idx < len(merged_ranges) and merged_ranges[idx][0] <= line <= merged_ranges[idx][1]:
        count += 1
    elif idx > 0 and merged_ranges[idx - 1][0] <= line <= merged_ranges[idx - 1][1]:
        count += 1

    try:
        line = int(input())
    except:
        break

print(count)