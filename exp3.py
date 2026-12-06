def is_palindrome(s):
    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False

    return True


t = int(input())

for _ in range(t):
    reading = int(input())
    distance = 0

    while True:
        reading = (reading + 1) % 1000000
        distance += 1

        s = str(reading).zfill(6)

        if is_palindrome(s):
            print(s, distance)
            break