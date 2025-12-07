from collections import defaultdict

row = input() 
matrix = [row]
operations = []
while row:
    row = input()
    if row[0] == ' ' or row[0].isdigit():
        matrix.append(row)
    else:
        operations.extend(row.split())
        break
        
n, m = len(matrix), max(len(row) for row in matrix)
total = 0

numbers = defaultdict(list)
for i in range(n):
    for k in range(m):
        numbers[k].append(matrix[i][k])

operations_pointer = 0
nums = []
for i in range(m):
    string = ''.join(numbers[i]).strip().lstrip()
    if string.isdigit():
        nums.append(int(string))
    else:
        if operations[operations_pointer] == '*':
            curr_num = 1
            for num in nums:
                curr_num *= num
            total += curr_num
        else:
            total += sum(nums)
        operations_pointer += 1
        nums = []

if operations[operations_pointer] == '*':
    curr_num = 1
    for num in nums:
        curr_num *= curr_num
    total += curr_num
else:
    total += sum(nums)
operations_pointer += 1

print(total)


    









