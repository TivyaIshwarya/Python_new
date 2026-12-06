n = int(input())
songs = input().split()

last_seen = {}

left = 0
best_start = 0
max_length = 0

for right in range(n):
    song = songs[right].lower()

    if song in last_seen:
        left = max(left, last_seen[song] + 1)

    last_seen[song] = right

    length = right - left + 1

    if length > max_length:
        max_length = length
        best_start = left

print(max_length)
print(*songs[best_start:best_start + max_length])