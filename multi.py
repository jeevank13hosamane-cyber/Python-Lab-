""" Write a Python program that displays the multiplication table for a user-provided
number using a for loop. The program should also allow the user to repeat the process
for another number using a while loop"""

while True:
    n=int(input("Enter a number : "))
    for i in range(1,11):
        print(n," X ",i," = ",n*i)
    ch=input("Do you want to continue for another number? (YES/NO) :")
    if ch == 'YES':
        continue
    elif ch=='NO':
        break
    else:
        print("Invalid input. Please enter YES or NO.")