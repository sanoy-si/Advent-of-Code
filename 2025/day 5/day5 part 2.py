from bisect import bisect_left
line = [int(i) for i in input().split('-')]
ranges = [line]
while line:
    try:
        line = input()
    except:
        break
    line = [int(i) for i in line.split('-')]
    ranges.append(line)
    
ranges.sort()
merged_ranges = []
for left, right in ranges:
    if merged_ranges and merged_ranges[-1][1] >= left:
        merged_ranges[-1][1] = max(merged_ranges[-1][1], right)
    else:
        merged_ranges.append([left, right])

count = 0
for left, right in merged_ranges:
    count += right - left + 1

print(count)
