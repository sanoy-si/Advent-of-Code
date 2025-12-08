ranges = [[int(i) for i in i.split('-')] for i in input().split(',')]
ranges.sort()
merged_ranges = []
for left, right in ranges:
    if merged_ranges and merged_ranges[-1][-1] >= left:
        merged_ranges[-1][-1] = max(merged_ranges[-1][-1], right)
    else:
        merged_ranges.append([left, right])

ranges = merged_ranges
total = 0
for left, right in ranges:
    for num in range(left, right + 1):
        num = str(num)
        n = len(num)
        if n == 1:
            continue
        for i in range(1, n):
            if n % i:
                continue
            curr = num[:i]
            valid = True
            for j in range(0, n, i):
                if curr != num[j:j + i]:
                    valid = False
                    break
            
            if valid:
                total += int(num)
                break

print(total)
