n = int(input())
passengers = list(map(int, input().split()))

total = sum(passengers)

if total % n != 0:
    print(-1)

else:
    target = total // n
    balance = 0
    moves = 0

    for i in range(n - 1):
        balance += passengers[i] - target
        moves += abs(balance)

    print(moves)