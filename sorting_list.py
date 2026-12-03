"""Create a Python program to input list of integers and display the list sorted in
ascending and descending order"""
numbers=input("Enter the numbers separated by the spaces : ").split()
con_numbers=[]
for num in numbers:
    try:
        con_numbers.append(int(num))
    except ValueError:
        print(f"Invalid input {num} is ignored")
if con_numbers:
    con_numbers.sort()
    print("In acending order : ",con_numbers)
    con_numbers.sort(reverse=True)
    print("In decending order : ",con_numbers)
else:
    print("No valid input provided")   