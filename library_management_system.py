#print(f"{librarian_username} logged in at {hours}:{minutes}:{seconds} on {strftime("%d")}/{strftime("%m")}/{strftime("%Y")} ")
from random import choice,randint
from time import strftime
import json
hours=strftime('%H')
minutes=strftime("%M")
seconds=strftime("%S")
day=("Monday","Tuesday","Wednesday")
classes=("H","I","J","K","L","G")
import json
with open("student.db","r") as f:
    student_data=json.load(f)
with open("teacher.db","r") as ft:
    teachers_data=json.load(ft)

librarian_username="abc" 
libarian_password="abc"
print("*"*100)
print("-"*100)
print("Welcome To Arya College Library".center(100))
print("-"*100)
print("*"*100)
print("--:E- Library App: For Students and Teachers:--".center(100).title())
print("-"*100)
while True:
 with open("student.json","w+") as fs:
    print("Main Menu".center(100))
    print("\t1. Student")
    print("\t2. Teachers")
    print("\t3. Librarian")
    print("\t4. Exit")
    menu_choice=int(input("Enter the choice out of following options:"))
   
    if menu_choice==1:
        while True:
            print("welcome to student menu".center(100).title())
            print("\t1.Login\n \t2. Change Password\n\t3. Back To previous menu".title())
            student_menu_choice=int(input("Enter the choice:"))

            if student_menu_choice==1:
                student_input_username=input("Enter the student username: ")
                if student_input_username in student_data["username"]:
                    s_index=student_data["username"].index(student_input_username)
                    
                    student_input_password=input("Enter your password: ")
                    if student_input_password==student_data["user_password"][s_index]:
                        print(f"{student_data['username'][s_index]} logged in at {hours}:{minutes}:{seconds} on {strftime("%d")}/{strftime("%m")}/{strftime("%Y")} ")
                        print(f"Welcome {student_data['Name'][s_index]} !!! What would you like to do ?")
                        while True:
                            print("\t1.Show books\n\t2.Change Password\n\t3.Back to main menu\n\t")
                            student_choice=int(input("Enter the choice number: "))
                            if student_choice==1:
                                if student_data["books"][s_index] ==[]:
                                        print("You haven't issued any books yet.!!!")
                                else:
                                    print("You have issued these books: ")
                                    for i in student_data["books"][s_index]:
                                        print(f">{i}",sep=">")
                            
                            elif student_choice==3:
                                break
                    else:
                        print("Wrong Password.")
                        continue
                else:
                    print("Invalid Username.!!!!!")
                    continue
            elif student_menu_choice==2:
                student_input_username=input("Enter the student username: ")
                if student_input_username in student_data["username"]:
                    s_index=student_data["username"].index(student_input_username)
                    student_data["user_password"][s_index]=input("Enter the new password: ")
                    print("--Password Changed Successfully.!!!--")
                else:
                    print("Invalid Username.Try Again")
                    continue

            elif student_menu_choice==3:
                break
            else:
                print("Invalid Choice!!!!")
                continue
    elif menu_choice==2:
        while True:
            print("---teachers menu----".center(100).title())
            print("What would you like to do?:-\n\t1.Login\n\t2.Change Password\n\t3.Back to previous menu")
            teacher_menu_choice=int(input("Enter you choice: "))
            if teacher_menu_choice==3:
                break
            elif teacher_menu_choice==2:
                teacher_username=input("Enter your username: ")
                if teacher_username in teachers_data["username"]:
                    t_index=teachers_data["username"].index(teacher_username)
                    teachers_data["user_password"][t_index]=input("enter new password".title())
                    print("password changed successfully!!!".title())
            elif teacher_menu_choice==1:
                username_teacher=input("Enter your username: ")   
                if username_teacher in teachers_data["username"]:
                    t1_index=teachers_data["username"].index(username_teacher)
                    password_teacher=input("Enter your password: ")
                    if password_teacher==teachers_data["user_password"][t1_index]:
                        print(f"{username_teacher} logged in at {hours}:{minutes}:{seconds} on {strftime("%d")}/{strftime("%m")}/{strftime("%Y")} ")
                        while True:
                            print(f"Welcome {teachers_data['Name'][t1_index]}, What would you like to do ?:")
                            print("Options:-\n\t1.Show books\n\t2.Show Timetable\n\t3.Return to menu")
                            teacher_login_choice=int(input("enter choice: ".title()))
                            if teacher_login_choice==3:
                                break
                            elif teacher_login_choice==1:
                                print(f"You have borrowed the following books:\n{teachers_data['books'][t1_index]}")
                                continue
                            elif teacher_login_choice==2:
                                print("Your Today's Timetable is :-")
                                print(f"{"Day":^10} {"Batch":^10}")
                                for j in range(3):
                                    timetable=choice(classes)
                                    print(f"{day[j]:^10} {timetable:^10}")
                                continue
                else:
                    print("Wrong Username!!!! ")
                    continue
    elif menu_choice==3:
        while True:
            print("--Welcome To Libarian Menu--".center(100))
            print("\t1.LOGIN\n \t2.Back To previous menu".title())
            choice_librarian=int(input("Enter the choice:"))
            if choice_librarian==1:
                lib_user=input("Enter the Librarian Username: ")
                if lib_user==librarian_username:
                    lib_pass=input("Enter the password: ")
                    if lib_pass==libarian_password:
                            print(f"{lib_user} logged in at {hours}:{minutes}:{seconds} on {strftime("%d")}/{strftime("%m")}/{strftime("%Y")} ")
                            while True:
                                print(f"WELCOME Librarian {librarian_username} !How may I help you ?Press for the action:-")
                                print("1. Show records\n2. Add\n3. Clear\n4.Add books to a account\n5. Exit")
                                edit_librarian=int(input("Do you like to do any operation:-"))
                                if edit_librarian==1:
                                    print("Show Records:-\n1.Teachers Records\n2.Students Records")
                                    show_records=int(input("Choose Option: "))
                                    if show_records==2:
                                            print("The student_data for the  E-library is as follows:-")
                                            print(f"{"Student_ID":^10}{"Name":^20}{"Username":^10}")
                                            for i in range(len(student_data["Student_ID"])):
                                                print(f"{student_data['Student_ID'][i]:^10}{student_data['Name'][i]:^20}{student_data['username'][i]}")
                                                continue
                                    elif show_records==1:
                                            print("The Teachers records for the  E-library is as follows:-")
                                            print(f"{"Teachers_ID":^10}{"Name":^20}{"Username":^10}")
                                            for i in range(len(teachers_data["Teachers_ID"])):
                                                    print(f"{teachers_data['Teachers_ID'][i]:^10}{teachers_data['Name'][i]:^20}{teachers_data['username'][i]}")
                                                    continue
                                elif edit_librarian==2:
                                    print("Enter the details to be added: ")
                                    name=input("Enter the name: ")
                                    std_id=int(input("Enter the Student ID: "))
                                    username=input("Enter the username for the user: ")
                                    user_password=input("Enter the password: ")
                                    student_data["Name"].append(name)
                                    student_data["Student_ID"].append(std_id)
                                    student_data["username"].append(username)     
                                    student_data["user_password"].append(user_password)
                                    student_data["books"].append([])
                                    print("\n New Updated Database:-\n")
                                    print(f"{"Student_ID":^10}{"Name":^20}{"Username":^10}")
                                    for i in range(len(student_data["Student_ID"])):
                                        print(f"{student_data['Student_ID'][i]:^10}{student_data['Name'][i]:^20}{student_data['username'][i]}")
                                    with open("student.db","w") as f:
                                        json.dump(student_data,f)
                                    continue

                                elif edit_librarian==3:
                                    exit_librarian=input("Do you really want to clear student data (y/n) ?")
                                    if exit_librarian=='y':
                                        student_data.clear()
                                        print(f"The data has been cleared by {librarian_username} at {hours}:{minutes}:{seconds} {strftime("%d")}/{strftime("%m")}/{strftime("%Y")}.")
                                    elif exit_librarian=='n':
                                        continue
                                    else:
                                        print("Inavlid Choice!!!")
                                        continue
                                elif edit_librarian==4:
                                    add_book=input("Enter S for student or T for teacher: ").upper()
                                    if add_book=="S":
                                       student_username=input("Enter the username of the student: ")
                                       std_index=student_data["username"].index(student_username)
                                       books_name_std=input("Enter the name of books with comma separation: ").split(",")
                                       for books in books_name_std:
                                           student_data["books"][std_index].append(books)
                            
                                elif edit_librarian==5:
                                    break
                            
                    else:
                        print("Invalid Password .....Try Again.")
                        continue
                else:
                    print("Invalid Username.")
                    continue
                continue
            elif choice_librarian==2:
                break
            else:
                print("Invalid Choice")
            
    elif menu_choice==4:
        exit_status=input("Do you really want to exit or not(y/n): ").lower().strip()
        if exit_status=='y' or exit_status=='n':
            if exit_status=='y':
                break
            elif exit_status=="n":
                continue
        else:
            print("Invalid Choice.\nTry again.")
    else:
        print("Invalid Choice.\nSelect valid option.")
        continue
print(f"Logged out at {hours}:{minutes}:{seconds} on {strftime("%d")}/{strftime("%m")}/{strftime("%Y")} ")
with open("student.db","w") as f:
    json.dump(student_data,f)
with open("teacher.db","w") as fs:
    json.dump(teachers_data,fs)
print("*"*100)
print("-"*100)
print("Thank You!!!! Hope our services helped you.".center(100))
print("-"*100)
print("*"*100,"\n")
print("*"*100)
print("-"*100)
print("Visit Again!!!!!".center(100))
print("-"*100)
print("*"*100)
