n = int(input())
accounts = {}

for _ in range(n):
    data = input().split()

    command = data[0]
    name = data[1]

    if command == "OPEN":
        amount = int(data[2])

        if name in accounts or amount < 500:
            print(f"{name} CANNOT OPEN")

        else:
            accounts[name] = amount
            print(f"{name} OPENED {amount}")

    elif command == "DEPOSIT":
        amount = int(data[2])

        if name not in accounts:
            print(f"{name} NO ACCOUNT")

        else:
            accounts[name] += amount
            print(f"{name} BALANCE {accounts[name]}")

    elif command == "WITHDRAW":
        amount = int(data[2])

        if name not in accounts:
            print(f"{name} NO ACCOUNT")

        elif accounts[name] - amount < 500:
            print(f"{name} INSUFFICIENT")

        else:
            accounts[name] -= amount
            print(f"{name} BALANCE {accounts[name]}")

    elif command == "TRANSFER":
        receiver = data[2]
        amount = int(data[3])

        if name not in accounts:
            print(f"{name} NO ACCOUNT")

        elif receiver not in accounts:
            print(f"{receiver} NO ACCOUNT")

        elif accounts[name] - amount < 500:
            print(f"{name} INSUFFICIENT")

        else:
            accounts[name] -= amount
            accounts[receiver] += amount

            print(f"{name} SENT {amount} TO {receiver}")

for name in sorted(accounts):
    print(name, accounts[name])