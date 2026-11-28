#Write a python program to demonstrate operator precedence and associativity
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
# Operator Precedence
print( a + b * c)
# Left-to-right Associativity
print (a - b - c)
# Right-to-left Associativity
print( a ** b ** c)
# Using Parentheses
print ((a + b) * c)
