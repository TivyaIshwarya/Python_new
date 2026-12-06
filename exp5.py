deliveries = input().split()

total = 0
wickets = 0
over_runs = 0
balls = 0
over = 1
pending = False

for delivery in deliveries:
    pending = True

    if delivery == "Wd" or delivery == "Nb":
        total += 1
        over_runs += 1

    elif delivery == "W":
        wickets += 1
        balls += 1

    else:
        runs = int(delivery)
        total += runs
        over_runs += runs
        balls += 1

    if balls == 6:
        print(f"Over {over}: {over_runs} runs, Score {total}/{wickets}")

        over += 1
        balls = 0
        over_runs = 0
        pending = False

if pending:
    print(f"Over {over} ({balls} balls): {over_runs} runs, Score {total}/{wickets}")