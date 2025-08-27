print("1. Addition (+)")
print("2. subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

option = int(input("Choose an operation: "))

if(option in [1,2,3,4]):

 num1 = int(input("Enter the first number: "))
 num2 = int(input("Enter the second number: "))

if (option == 1):
        result = num1 + num2

elif (option == 2):
        result = num1 - num2

elif (option == 3):
        result = num1 * num2        

elif (option == 4):
    if num2 != 0:
        result = num1 // num2
    else:
        print("Error: Division by zero is not allowed.")
else:
     print("Invalid input, please try again.")

print("The result is {}".format(result))  
     
