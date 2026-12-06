r, s = map(int, input().split())
n = int(input())

seats = [["." for _ in range(s)] for _ in range(r)]

for _ in range(n):
    data = input().split()

    command = data[0]

    if command == "BOOK":
        row_name = data[1]
        row = ord(row_name) - ord("A")

        start = int(data[2]) - 1
        count = int(data[3])

        end = start + count

        if (
            row < 0 or row >= r
            or start < 0 or end > s
            or count <= 0
        ):
            print("FAILED")
            continue

        available = True

        for j in range(start, end):
            if seats[row][j] == "X":
                available = False
                break

        if available:
            for j in range(start, end):
                seats[row][j] = "X"

            print(f"BOOKED {row_name}{start + 1} to {row_name}{end}")

        else:
            print("FAILED")

    elif command == "BEST":
        count = int(data[1])
        found = False

        for i in range(r):
            continuous = 0

            for j in range(s):
                if seats[i][j] == ".":
                    continuous += 1
                else:
                    continuous = 0

                if continuous == count:
                    start = j - count + 1

                    for k in range(start, j + 1):
                        seats[i][k] = "X"

                    row_name = chr(ord("A") + i)

                    print(f"BEST {row_name}{start + 1} to {row_name}{j + 1}")

                    found = True
                    break

            if found:
                break

        if not found:
            print("HOUSEFULL")

for i in range(r):
    row_name = chr(ord("A") + i)

    print(row_name, "".join(seats[i]))