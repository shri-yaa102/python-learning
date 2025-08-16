num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))

print("Addition:", num1 + num2)
print("substraction:", num1 - num2)
print("Multiplication:", num1 * num2)
#Handling Division with care

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Invalid input")        