n = int(input("Enter N : "))
for number in range(1, n + 1):
    if number == int(input(":")):
        print(f"Breaking for loop at number {number} (N was {n})")
        break
print(f"for loop number = {number} (up to {n})")
