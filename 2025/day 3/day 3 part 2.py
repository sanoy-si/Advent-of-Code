banks = [input()]
while True:
    try:
        banks.append(input())
    except:
        break

total = 0
for bank in banks:
    digits_indices = []
    for i in range(12):
        if digits_indices:
            current_digit_idx = max([idx for idx in range(digits_indices[-1] + 1, len(bank) - (11 - i))], key=lambda x: bank[x])
        else:
            current_digit_idx = max([idx for idx in range(len(bank) - 11)], key=lambda x: bank[x])
        digits_indices.append(current_digit_idx)
    total += int("".join([bank[idx] for idx in digits_indices]))

print(total)