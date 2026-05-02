birthdays = {}

while True:
    name = input("Enter name (or 'exit'): ")
    if name == "exit":
        break
    date = input("Enter birthday (DD-MM): ")
    birthdays[name] = date

print("\nSaved Birthdays:")
for n, d in birthdays.items():
    print(n, ":", d)