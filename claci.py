""" Implement a calculator using Python that takes two numbers as input and perform
basic operations( addition, subtraction, multiplication and division) based on the
user’s choice"""

print("Select operation -\n" )
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
ch=int(input("Enter choice(1/2/3/4): "))
a=float(input("Enter first number:"))
b=float(input("Enter second number:"))
if ch==1:
    print("Sum of numbers ",a," and ",b," is : ",a+b)
elif ch==2:
    print("Substaraction of numbers ",a," and ",b," is : ".a-b)
elif ch==3:
    print("Multiplicton of numbers ",a," and ",b," is :",a*b)
elif ch==4:
    if b==0:
        print("Division by 0 is not posible")
    else:
        print("Division of ",a," by ",b," is : ",a/b)
else:
    print("Invalid choice")