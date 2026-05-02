name = input("Enter your name: ")
birthday = input("Enter your birthday (DD-MM): ")

print("\nHello", name)
print("Your birthday is on", birthday)

today = input("Enter today's date (DD-MM): ")

if today == birthday:
    print("🎉 Happy Birthday", name, "🎂")
else:
    print("Today is not your birthday.")