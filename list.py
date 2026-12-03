"""Write a Python function that accepts a list of numbers and returns the sum and
average of the numbers"""
def sum_avg(number):
    sum1=sum(number)
    n=len(number)
    avg1=sum1/n
    return sum1,avg1

number=input("Enter the number superated by space : ").split()
con_numbers=[]
for i in number:
    try:
        con_numbers.append(int(i))
    except ValueError:
        print(f"Invalid input {i} is ignored")
sum,avg=sum_avg(con_numbers)
print("Sum of numbers : ",sum)
print("Average of numbers : ",avg)
