banks = [input()]
while True:
    try:
        banks.append(input())
    except:
        break

total = 0
for bank in banks:
    first_digit_idx = max([idx for idx in range(len(bank) - 1)], key=lambda x: bank[x])
    second_digit_idx = max([idx for idx in range(first_digit_idx + 1, len(bank))], key=lambda x: bank[x])
    total += int(bank[first_digit_idx] + bank[second_digit_idx])

print(total)