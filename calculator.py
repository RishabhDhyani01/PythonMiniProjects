num1 = float(input("enter num1 : "))
num2 = float(input("enter num2 : "))
operation = input("which operation do you wat to perform - '+','-','*','/','//','**'.'%' : ")
if(operation == "+"):
    print(num1 + num2)
elif(operation == "-"):
    print(num1 - num2)
elif(operation == "*"):
    print(num1 * num2)
elif(operation == "/"):
    if(num2 == 0):
        print("Cannot divide by 0")
    else:    
        print(num1 / num2)            
elif(operation == "//"):
    if(num2 == 0):
        print("Cannot divide by 0")
    else:    
        print(num1 // num2)             
elif(operation == "**"):
    print(num1 ** num2) 
elif(operation == "%"):
    if(num2 == 0):
        print("Cannot divide by 0")
    else:    
        print(num1 % num2)                             
else:
    print("Operation not supported")