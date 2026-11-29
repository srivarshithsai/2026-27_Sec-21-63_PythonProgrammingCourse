#for loop 
print("for loop")
number = int(input("enter a number: "))

for multiplier in range(1, 11):
    product = number * multiplier
    print(f"{number} x {multiplier} = {product}")
#while loop    
print("while loop")
multiplier = 1
while multiplier <= 10:
    product = number * multiplier
    print(f"{number} x {multiplier} = {product}")
    multiplier = multiplier + 1