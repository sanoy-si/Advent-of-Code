ranges = [[int(i) for i in i.split('-')] for i in input().split(',')]
total = 0
for curr_range in ranges:
    left, right = curr_range
    for num in range(left, right + 1):
        num = str(num)
        if len(num) % 2 == 0 and num[:len(num) // 2] == num[len(num)//2:]:
            total += int(num)
print(total)