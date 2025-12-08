count = 0
current = 50
while True:
    try:
        line = input()
    except:
        break
    if line[0] == 'L':
        current -= int(line[1:])
    else:
        current += int(line[1:])
    if current % 100 == 0:
        count += 1
print(count)
    