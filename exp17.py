n = int(input())

topper = "none"
highest = -1

for _ in range(n):
    data = input().split()

    name = data[0]
    marks = list(map(int, data[1:]))

    failed = []

    for i in range(5):
        if marks[i] < 35:
            failed.append(i)

    if len(failed) == 0:
        result = "PASS"

    elif len(failed) == 1 and marks[failed[0]] >= 30:
        marks[failed[0]] = 35
        result = "PASS (Grace)"

    else:
        result = "FAIL"

    total = sum(marks)

    print(f"{name}: Total {total}, {result}")

    if result != "FAIL" and total > highest:
        highest = total
        topper = name

print("Topper:", topper)