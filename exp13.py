street = input()

required = len(set(street))
frequency = {}

left = 0
unique = 0

min_length = len(street) + 1
best_start = 0

for right in range(len(street)):
    item = street[right]

    frequency[item] = frequency.get(item, 0) + 1

    if frequency[item] == 1:
        unique += 1

    while unique == required:
        length = right - left + 1

        if length < min_length:
            min_length = length
            best_start = left

        first_item = street[left]
        frequency[first_item] -= 1

        if frequency[first_item] == 0:
            unique -= 1

        left += 1

print(min_length, best_start + 1)
print(street[best_start:best_start + min_length])