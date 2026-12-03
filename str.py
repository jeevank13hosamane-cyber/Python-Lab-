""" Create a Python program that accepts a string and counts the frequency of each
character using a dictionary"""
def count_str(input_str):
    count={}
    for char in input_str:
        count[char]=1+count.get(char,0)
    return count
string=input("Enter the string : ")
count_dict=count_str(string)
print("Charracter Frequency :")
for char,count in count_dict.items():
    print(f"{char} : {count}")