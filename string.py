num1 = int(input("Enter first number:"))
num2= int(input("Enter first number:"))

operation = input("Choose operation(+,-,*,/):")

if operation == "+" :
    print("Result:",num1 + num2)

elif operation == "-" :
 print("Result:",num1 - num2)

elif operation == "*" :
    print("Result:",num1 * num2)

elif operation == "/" :
       if num2 != 0:
        print("Result:",num1 / num2)

       else:
        print("division not possible") 

