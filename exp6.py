groups = [
    "abc", "def", "ghi", "jkl",
    "mno", "pqrs", "tuv", "wxyz"
]

keypad = {" ": "0"}

for i in range(len(groups)):
    key = str(i + 2)

    for j in range(len(groups[i])):
        letter = groups[i][j]
        keypad[letter] = key * (j + 1)

message = input().lower()

result = []
time = 0
previous = ""

for letter in message:
    presses = keypad[letter]

    time += len(presses)

    if previous == presses[0] and letter != " ":
        time += 2

    result.append(presses)
    previous = presses[0]

print(" ".join(result))
print(time)