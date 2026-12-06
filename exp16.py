n = int(input())
total = 0

for _ in range(n):
    name, taken, returned = input().split()

    taken = int(taken)
    returned = int(returned)

    days = returned - taken

    if days < 0:
        print(f"{name}: INVALID")
        continue

    if days <= 14:
        fine = 0

    elif days <= 21:
        fine = (days - 14) * 2

    else:
        fine = 14 + (days - 21) * 5

    fine = min(fine, 100)
    total += fine

    print(f"{name}: {days} days, fine {fine}")

print("Collected:", total)