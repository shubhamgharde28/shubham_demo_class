class Student:
    def __init__(self, sid, snm, sadr, semail, sdept):
        self.stud_id = sid
        self.stud_name = snm
        self.stud_address = sadr
        self.stud_email = semail
        self.stud_department = sdept

    def __str__(self):
        return f'''
            Student Id : {self.stud_id} 
            Student Name : {self.stud_name}
            Student Address : {self.stud_address}
            Student Email : {self.stud_email}
            Student Department : {self.stud_department}
        '''
    
    def __repr__(self):
        return str(self)
    
students = []
def add_student():
    while True:
        print('Enter the student information...')
        stid = int(input('Enter Student Id : '))
        stnm = (input('Enter the student name : '))
        stadr = (input('Enter the student address : '))
        stemail = (input('Enter the student email : '))
        stdept = (input('Enter the student department : '))

        s1 = Student(sid = stid, snm = stnm, sadr = stadr, semail = stemail, sdept = stdept)
        students.append(s1)

        ch = input('Do you want to add more students info  -- Yes/No :')
        if ch.lower() in ['n', 'no']:
            break

def search_student_by_id():
    st_id = int(input('Enter student id for serach'))
    for stud in students:
        if stud.stud_id == st_id:
            return stud
        
def search_student_by_name():
    stud_list = []
    name = (input('Enter student name for search'))
    for stud in students:
        if stud.stud_name == name:
            # return stud
            stud_list.append(stud)
        return stud_list
    
def delete_student():
    sid = int(input('Enter Student ID : '))
    for stud in students:
        if stud.stud_id == sid:
            students.remove(stud)
            print('Student record deleted successfully..')
            break

def show_list_of_student():
    return students

def update_student():
    sid = int(input('enter student Id : '))
    for stud in students:
        if stud.stud_id == sid:
            name = input('Enter new name : ')
            stud.stud_name = name
            email = input('enter new Email : ')
            stud.stud_email = email
            print('student record updated successfully')
            break

while True:
    print('''
            1. add new student
            2. search student by id
            3. search student by name
            4. search student by name -- multiple
            5. delete student
            6. show list of students
            7. update student

    ''')

    choice = int(input('Enter your choice : '))

    if choice == 1:
        add_student()

    elif choice == 2:
        result = search_student_by_id()
        print(result)

    elif choice == 3:
        result = search_student_by_name()
        print(result)

    elif choice == 4:
        result = search_student_by_name()
        print(result)

    elif choice == 5:
        delete_student()

    elif choice == 6:
        result = show_list_of_student()
        print(result)

    elif choice == 7:
        update_student()

    else:
        print('Enter valid choice')

