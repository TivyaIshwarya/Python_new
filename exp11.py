n, budget = map(int, input().split())
spending = list(map(int, input().split()))

frequency = {0: 1}
first_index = {0: -1}

prefix = 0
count = 0
longest = 0

for i in range(n):
    prefix += spending[i]

    required = prefix - budget

    if required in frequency:
        count += frequency[required]

        length = i - first_index[required]
        longest = max(longest, length)

    frequency[prefix] = frequency.get(prefix, 0) + 1

    if prefix not in first_index:
        first_index[prefix] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)