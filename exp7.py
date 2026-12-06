p = int(input())
n = int(input())
words = input().split()

used = set()
previous = ""
longest = ""
lost = False

for i in range(n):
    word = words[i].lower()
    player = (i % p) + 1
    reason = ""

    if len(word) < 3:
        reason = "TOO SHORT"

    elif i > 0 and word[0] != previous[-1]:
        reason = "WRONG START"

    elif word in used:
        reason = "REPEATED"

    if reason != "":
        print(f"Player {player} loses at turn {i + 1}: {reason}")
        lost = True
        break

    used.add(word)
    previous = word

    if len(word) > len(longest):
        longest = words[i]

if not lost:
    print("No one lost. Longest word:", longest)