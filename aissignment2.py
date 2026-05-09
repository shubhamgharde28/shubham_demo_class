# class Student:

#     def __init__(self, sid, snm, sadr, semail, sdept):
#         self.stud_id = sid
#         self.stud_name = snm
#         self.stud_address = sadr
#         self.stud_email = semail
#         self.stud_dept = sdept


#     def __str__(self):    #string representation method
#         return f'''
#             Student Id : {self.stud_id}
#             Student Name : {self.stud_name}
#             Student Address : {self.stud_address}
#             Student Email : {self.stud_email}
#             Student Deapartment : {self.stud_dept}
#         '''
    
#     def __repr__(self):
#         return str(self)

# s1 = Student(sid = 101, snm="Tushar", sadr="Nagpur", semail="tushar@gmail.com", sdept="IT")
# s2 = Student(sid = 102, snm="Lakki", sadr="Nagpur", semail="lakki@gmail.com", sdept="MCM")

# print(s1)
# print(s2)
# print(type(s1))


# class Student:

#     # step --> 2
#     def __init__(self):   #    object ko initialize karne ke liye
#         pass


#     # step --> 3
#     def __str__(self):    #  representation ke liye
#         pass

#     # step --> 1
#     def __new__(cls):    #   memory allocation
#         pass


# s1 = Student()


# Student_list = [s1,s2]   # complex obkects ko list me dal diya--> complex of the complex type
# print(Student_list)




# ------------------------------------------------------------------------------

class Student:

    def __init__(self, sid, snm, sadr, semail, sdept):
        self.stud_id = sid
        self.stud_name = snm
        self.stud_address = sadr
        self.stud_email = semail
        self.stud_dept = sdept


    def __str__(self):    #string representation method
        return f'''
            Student Id : {self.stud_id}
            Student Name : {self.stud_name}
            Student Address : {self.stud_address}
            Student Email : {self.stud_email}
            Student Deapartment : {self.stud_dept}
        '''
    
    def __repr__(self):
        return str(self)
    

student = []

while True:

    print("Enter Student Information  -->")
    stid = int(input('Enter Student Id : '))
    stnm = input('Enter Student Name : ')
    stem = input('Enter Student Email : ')
    stadr = input('Enter Student Address : ')
    stdept = input('Enter Student Department : ')

    s1 = Student(sid=stid, snm=stnm, sadr=stadr, semail=stem, sdept=stdept)

    student.append(s1)


    ch = input('Do you want to add more students info -- Yes/No : ')
    if ch.lower() in ['n', 'no']:
        break

print('Here are the list of Students...', student)