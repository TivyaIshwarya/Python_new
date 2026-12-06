def convert_time(time):
    hour, minute = map(int, time.split(":"))
    return hour * 60 + minute


n = int(input())

parking = {}
collected = 0

for _ in range(n):
    action, car, time = input().split()
    minutes = convert_time(time)

    if action == "IN":
        if car in parking:
            print(f"{car} ALREADY INSIDE")
        else:
            parking[car] = minutes

    elif action == "OUT":
        if car not in parking:
            print(f"{car} NOT FOUND")

        else:
            duration = minutes - parking[car]

            hours = max(1, (duration + 59) // 60)

            fee = 20 + (hours - 1) * 10

            collected += fee

            print(f"{car} paid {fee} for {duration} min")

            del parking[car]

print("Still inside:", len(parking))
print("Collected:", collected)