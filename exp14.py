t = int(input())

for _ in range(t):
    code = input()
    digits = list(code)

    i = len(digits) - 2

    while i >= 0 and digits[i] >= digits[i + 1]:
        i -= 1

    if i < 0:
        print("NO UPGRADE")
        continue

    j = len(digits) - 1

    while digits[j] <= digits[i]:
        j -= 1

    digits[i], digits[j] = digits[j], digits[i]

    digits[i + 1:] = reversed(digits[i + 1:])

    new_code = "".join(digits)
    difference = int(new_code) - int(code)

    print(new_code, difference)