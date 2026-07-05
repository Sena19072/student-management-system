print("*** welcome to student management system ***")

my_students = {
    "344332" : ["sena", "computer engineering"],
    "676687" : ["ibrahim", "electrical engineering"],
    "987654" : ["ayse", "medicine"] 
}
def add_student():
    student_id = input("enter student id:")
    student_name = input("enter student name:")
    student_department = input("enter student department:")
    my_students[student_id]=[student_name, student_department]
def view_students():
    for student_id, student_info in my_students.items():
        print(f"ID: {student_id}, Name: {student_info[0]}, Department: {student_info[1]}")
def delete_student():
    student_id = input("enter student id to delete:")
    if student_id in my_students:
        del my_students[student_id]
        print("student deleted successfully.")
    else:
        print("student not found.")
def update_student():
    student_id = input("enter student id to update:") # güncellenecek öğrencinin id'si alındı
    if student_id in my_students:
        student_name = input("enter new student name:")
        student_department = input("enter new student department:")
        my_students[student_id] = [student_name, student_department]
        print("student updated successfully.")
    else:
        print("student not found.")

def filter_students():
    dept = input("Enter department name to filter: ").lower() # .lower() harfleri küçültür ki eşleşme kolay olsun
    
    # İşte o sihirli tek satır:
    # my_students içindeki bilgileri dönüyoruz, eğer bölüm kullanıcının girdiğine eşitse ismi listeye ekliyoruz.
    filtered_names = [info[0] for info in my_students.values() if info[1].lower() == dept]
    
    if filtered_names:
        print(f"Students in {dept}: {filtered_names}")
    else:
        print("No students found in this department.")

while True:
    print("1. Add student")
    print("2. Remove student")
    print("3. Update student")
    print("4. View students")
    print("5. Filter students")
    choice = input("enter your choice (1-5) or 'g' to exit:")
    if choice == "1" :
        add_student()
    elif choice == "2":
        delete_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        view_students()
    elif choice == "5":
        filter_students()
    elif choice == "g":
        break
    else:
        print("invalid choice. please try again.")


