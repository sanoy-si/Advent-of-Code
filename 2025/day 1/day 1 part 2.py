count = 0
current = 50
while True:
    try:
        line = input()
    except:
        break
    if line[0] == 'L':
        for i in range(int(line[1:])):
            current -= 1
            if current % 100 == 0:
                count += 1
    else:
        for i in range(int(line[1:])):
            current += 1
            if current % 100 == 0:
                count += 1

print(count)
    