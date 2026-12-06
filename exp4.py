day, month = map(int, input().split("/"))

days_in_month = [
    31, 28, 31, 30, 31, 30,
    31, 31, 30, 31, 30, 31
]

weekdays = [
    "Thursday", "Friday", "Saturday",
    "Sunday", "Monday", "Tuesday",
    "Wednesday"
]

if month < 1 or month > 12:
    print("Invalid Date")

elif day < 1 or day > days_in_month[month - 1]:
    print("Invalid Date")

else:
    day_number = day

    for i in range(month - 1):
        day_number += days_in_month[i]

    weekday = weekdays[(day_number - 1) % 7]

    if weekday == "Saturday" or weekday == "Sunday":
        status = "Holiday"
    else:
        status = "Working"

    print(weekday, "Day", day_number, status)