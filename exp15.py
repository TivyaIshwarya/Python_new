menu = {
    "T": ("Tea", 10),
    "C": ("Coffee", 15),
    "S": ("Samosa", 12),
    "V": ("Vada", 8),
    "P": ("Puff", 20)
}

orders = input().upper().split()

quantity = {}
invalid = 0
total = 0

for code in orders:
    if code in menu:
        quantity[code] = quantity.get(code, 0) + 1
    else:
        invalid += 1

for code in menu:
    if code in quantity:
        name, price = menu[code]
        qty = quantity[code]

        amount = qty * price
        total += amount

        print(f"{name} x {qty} = {amount}")

print("Invalid codes:", invalid)
print("Total:", total)