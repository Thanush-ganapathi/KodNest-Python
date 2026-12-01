def add(number1,number2):
    result=number1+number2 
    return result

def subtract(number1,number2):
    result=number1-number2
    return result

def multiply(number1,number2):
    result=number1*number2
    return result

def division(number1,number2):
    result=number1/number2
    return result

number1=float(input()) 
number2=float(input())

print(f"Addition of the two numbers: {add(number1,number2)}")
print(f"Subtraction of the 2 numbers is : {subtract(number1,number2)}")
print(f"Multiplication of the 2 numbers: {multiply(number1,number2)}")
print(f"Division of 2 numbers : {division(number1,number2)}")


