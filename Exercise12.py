# CRUD with dictionary
students = [{"name": "john",
             "Surname": "Polydoras",
             "FatherName": "Konstantinos",
             "Age": 42,
             "Class": 1,
             "idCard": 1038942,
             "id": 1000},
            {
                "name": "Maria",
                "Surname": "Papadopoulou",
                "FatherName": "Georgios",
                "Age": 21,
                "Class": 1,
                "idCard": 2038451,
                "id": 1001
            },
            {
                "name": "Nikos",
                "Surname": "Dimitriou",
                "FatherName": "Alexandros",
                "Age": 22,
                "Class": 2,
                "idCard": 2038452,
                "id": 1002
            },
            {
                "name": "Giannis",
                "Surname": "Papadopoulos",
                "FatherName": "Vasilis",
                "Age": 24,
                "Class": 5,
                "idCard": 2035456,
                "id": 1003
            },
            {
                "name": "Georgios",
                "Surname": "Papadopoulos",
                "FatherName": "Ioannis",
                "Age": 45,
                "Class": 3,
                "idCard": 2325452,
                "id": 1004
            },
            ]


def check_student(x, y, z):
    for stud in students:
        if stud["name"] == x and stud["Surname"] == y and stud["FatherName"] == z:
            print("The student you entered exists with these details")
            print_student_details(stud["id"], False)
            return True
    else:
        return False


def print_student_details(x, all_students):
    if x != 0:
        for student in students:
            if student["id"] == int(x):
                print(
                    f"id: {student['id']} "
                    f"Name: {student['name']} "
                    f"Surname: {student['Surname']} "
                    f"FatherName: {student['FatherName']} "
                    f"Age: {student['Age']} "
                    f"Class: {student['Class']} "
                    f"idCard: {student['idCard']}"
                )
    elif all_students:
        for student in students:
            print(
                f"id: {student['id']} "
                f"Name: {student['name']} "
                f"Surname: {student['Surname']} "
                f"FatherName: {student['FatherName']} "
                f"Age: {student['Age']} "
                f"Class: {student['Class']} "
                f"idCard: {student['idCard']}"
            )
    else:
        for student in students:
            print(f"{student['name']} {student['FatherName'][0]} {student['Surname']}")


def get_name():
    while True:
        name = input("Enter  name: ").strip()

        if not name:
            print("Name must not be empty.")
        elif not name.isalpha():
            print("field must contain only letters.")
        else:
            return name


def get_surname():
    while True:
        surname = input("Enter  surname: ").strip()

        if not surname:
            print("surname must not be empty.")
        elif not surname.isalpha():
            print("All fields must contain only letters.")
        else:
            return surname


def get_fathername():
    while True:
        fathername = input("Enter  father name: ").strip()

        if not fathername:
            print("father name must not be empty.")
        elif not fathername.isalpha():
            print("field must contain only letters.")
        else:
            return fathername


def get_age():
    # Get valid age
    while True:
        age_input = input("Enter your age: ").strip()
        if age_input.isdigit() and int(age_input) > 0:
            age = int(age_input)
            break
        else:
            print("Age must be a positive integer.")

    return age


def get_class():
    # Get valid class (1-6)
    while True:
        class_input = input("Enter your class (1-6): ").strip()
        if class_input.isdigit() and 1 <= int(class_input) <= 6:
            class_num = int(class_input)
            break
        else:
            print("Class must be an integer between 1 and 6.")

    return class_num


def get_id_card():
    # Get valid ID card (letters and numbers only)
    while True:
        id_card = input("Enter  ID card: ").strip()
        if id_card.isalnum():
            break
        else:
            print("ID Card must contain only letters and numbers.")

    return id_card


def get_id():
    # Get valid ID (numbers only)
    while True:
        id_student = input("Enter  ID student: ").strip()
        if id_student.isdigit():
            break
        else:
            print("ID must contain only numbers.")

    return id_student


def insert_student():
    name = get_name()
    surname = get_surname()
    fathers_name = get_fathername()
    if check_student(name, surname, fathers_name):
        option_2 = input("Do u want to Continue with these details? 1:Yes 2:No ")
        if option_2 == "2":
            print("Exit without save:")
            main()
    age = get_age()
    class1 = get_class()
    idcard = get_id_card()
    students.append({
        "name": name,
        "Surname": surname,
        "FatherName": fathers_name,
        "Age": int(age),
        "Class": int(class1),
        "idCard": idcard,
        "id": next_id()
    })


def next_id():
    return max({student["id"] for student in students}) + 1


def get_valid_input(last_number):
    while True:
        try:
            value = int(input(f"\nEnter a number (1 to {last_number}): "))
            if 1 <= value <= last_number:
                return str(value)
            else:
                print(f"Number must be between 1 and {last_number}.")
        except ValueError:
            print("Invalid input. Please enter an integer.")


def search_pupil_by_surname(surname):
    return [student for student in students if student["Surname"] == surname]


def update_pupil_by_id(id_update):
    update_student = None
    for student in students:
        if student["id"] == int(id_update):
            update_student = student
            break
    if update_student is None:
        print("Student not found!")
        return

    print("--------------------------------")
    print("Επέλεξε το πεδίο που θέλεις να κάνεις ενημέρωση")
    menu = ["1: name",
            "2: Surname",
            "3: FatherName",
            "4: Age",
            "5: Class",
            "6: idCard"]
    for option in menu:
        print(str(option), end=" ")
    choice = get_valid_input(6)
    if choice == "1":
        update_student["name"] = get_name()
    elif choice == "2":
        update_student["Surname"] = get_surname()
    elif choice == "3":
        update_student["FatherName"] = get_fathername()
    elif choice == "4":
        update_student["Age"] = get_age()
    elif choice == "5":
        update_student["Class"] = get_class()
    else:
        update_student["idCard"] = get_id_card()


def main():
    print("---------------------------------------------------------------")
    menu = {1: ":Δημιουργία Εγγραφής",
            2: ":Εκτύπωση",
            3: ":Ενημέρωση Εγγραφής",
            4: ":Διαγραφή Εγγραφής",
            5: ":Έξοδος"}
    while True:
        print("-----------------------------------------------------------")
        for option in menu:
            print(str(option) + " " + menu[option], end=" ")
        choose_option = get_valid_input(5)
        if choose_option == "1":
            insert_student()

        elif choose_option == "2":
            menu2 = {1: ":Εκτύπωση Μαθητή",
                     2: ":Εκτύπωση όλων των μαθητών",
                     3: ":Εκτύπωση μόνο ονομάτων μαθητών"}
            for option in menu2:
                print(str(option) + " " + menu2[option], end=" ")
            choose_option2 = get_valid_input(3)
            if choose_option2 == "1":
                std_id = int(input("\nGive the student id"))
                print_student_details(std_id, False)
            elif choose_option2 == "2":
                print_student_details(0, True)
            elif choose_option2 == "3":
                print_student_details(0, False)

        elif choose_option == "3":
            menu3 = {1: ":Αναζήτηση με επώνυμο",
                     2: ":Αναζήτηση με id", }
            for option in menu3:
                print(str(option) + " " + menu3[option], end=" ")
            choose_option3 = get_valid_input(2)
            if choose_option3 == "1":
                surname_list = search_pupil_by_surname(get_surname())
                if len(surname_list) > 1:
                    print("There is more than 1 student with this Surname,Enter an id to update")
                    for item in surname_list:
                        print_student_details(item["id"], True)
                    update_pupil_by_id(get_id())
                else:
                    for item in surname_list:
                        print_student_details(item["id"], True)
                        update_pupil_by_id(item["id"])
            elif choose_option3 == "2":
                print_student_details(int(get_id()), False)
                update_pupil_by_id(get_id())

main()
