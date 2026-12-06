n = int(input())
entries = list(map(int, input().split()))

present = set()
proxy = 0
absent = []

for roll in entries:
    if roll < 1 or roll > n:
        proxy += 1

    elif roll in present:
        proxy += 1

    else:
        present.add(roll)

for roll in range(1, n + 1):
    if roll not in present:
        absent.append(roll)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)