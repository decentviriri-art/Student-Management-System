print("==================================")
print("Student Management System")
print("1.Add Students")
print("2.View Students")
print("3.Search Students")
print("4.Update Students")
print("5.Delete Students")
print("6.Show Average Marks")
print("7.Show Top Student")
print("8.Exit")
print("==================================")

names=[]
marks=[]

def student_name():
    return input("Enter student name:")
def student_marks():
    return float(input("Enter your marks:"))
def student_searching():
    return input("Enter student name:")
def student_update():
    return float(input("Updated marks:"))
def student_delete():
    return input("Enter student to delete:")

while True:
    option =input("Enter the option:")
    if option== "1":
        student=student_name()
        mark=student_marks()
        names.append(student)
        marks.append(mark)
        print(f"{student} added successfully.")
    elif option== "2":
        if len(names)==0:
            print("No students found")
        else:
            for i in range(len(names)):
                print(f"{names[i]}:{marks[i]}")
    elif option == "3":
        found= False
        search= student_searching()
        for i in range(len(names)):
            if search == names[i]:
                found=True
                print("Student found")
                print(f"Name:{names[i]}")
                print(f"Marks:{marks[i]}")
        if not found:   
         print("Not found")
    elif option == "4":
        found=False
        stud_name =input("Enter student name:")
        for i in range(len(names)):
            if stud_name==names[i]:
                found=True
                new_mark=student_update()
                marks[i]=new_mark
                print("Updated successfully")
        if not found:
            print("Students not found")
    elif option == "5":
        stud_name=input("Enter student name:")
        found=False
        for i in range(len(names)):
            if stud_name== names[i]:
                found=True
                stud_name=names.pop(i)
                marks.pop(i)
                print("Student deleted successfully.")
                break
        if not found:
            print("Students not found")
        
    elif option == "6":
        total=0
        if len(marks)==0:
            print("No marks present")
        else:
            for i in range(len(marks)):
                total=total+marks[i]
                average=total/float(len(marks))
            print(f"Average:{average}")
    elif option == "7":
        if len(marks) == 0:
          print("No students found")
        else:
          highest = max(marks)
          index = marks.index(highest)

          print("===== Top Student =====")
          print(f"Name  : {names[index]}")
          print(f"Marks : {highest}")
            
          
    elif option== "8":
        print("Exit")
        break
    else:
        print("Invalid option")
        
    
    
