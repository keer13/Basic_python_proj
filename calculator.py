num=int(input("Enter a first number: "))
sign=input("Enter the operator (+, -, *, /): ")
num2=int(input("Enter a second number: "))
if sign=='+':
    print(num+num2)
elif sign=='-':
    print(num-num2)
elif sign=='*':
    print(num*num2)
elif sign=='/':
    if num2!=0:
        print(num/num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operator. Please use +, -, *, or /.")