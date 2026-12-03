"""Write a program to maintain a dictionary of student names and their grades.
Implement function to add, delete, search and list the student record"""

student={}
def dict_op(action,name=None,grade=None):
    if action=="add":
        student[name]=grade
        print("Added succesfully")
    elif action == 'delete':
        if name in student:
            del student[name]
            print("Deliton succesfull")
        else:
            print("Student record not found")
    elif action == 'search':
        if name in student:
            print("Student : ",name,", Grade : ",student[name])
        else:
            print("Student record not found")
    elif action=="list":
        if student:
            print("The student Record: ")
            for n,i in student.items():
                print("Student : ",n," , grade : ",i)
        else:
            print("Student record not found")
    else:
        print("Invalid action")



while True:
    print("\nThe list of operation for student dictionary: ")
    print("1. Add student details ")
    print("2. Delete student details")
    print("3. Search student details")
    print("4. List studen details")
    print("5. Exit")
    ch=int(input("Enter your choice : "))
    if ch==1:
        name=input("Enter the student name : ")
        grade=input("Enter the grade :")
        dict_op("add",name,grade)
    elif ch==2:
        name=input("Enter the name of student to delete: ")
        dict_op("delete",name)
    elif ch==3:
        name=input("Enter the student name to search: ")
        dict_op("search",name)
    elif ch==4:
        dict_op("list")
    elif ch==5:
        print("Exiting")
        break
    else:
        print("Invalid Choice, try again")
