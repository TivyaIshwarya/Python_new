balance = int(input())
n = int(input())

done = 0
blocked = 0
spent = 0

for i in range(1, n + 1):
    source, destination, hour = map(int, input().split())

    distance = abs(destination - source)

    fare = 10 + distance * 2

    if 8 <= hour <= 10 or 17 <= hour <= 19:
        fare += 5

    if balance >= fare:
        balance -= fare
        spent += fare
        done += 1

        print(f"Trip {i}: {fare} | Balance {balance}")

    else:
        blocked += 1

        print(f"Trip {i}: BLOCKED (need {fare}, have {balance})")

print(f"Done {done}, Blocked {blocked}, Spent {spent}")