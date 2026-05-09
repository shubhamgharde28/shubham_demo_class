# student
#     roll num
#     NameError
# subject
# resultcard
# marks

# num = 10 
# int

# float

# student 

# class Student:
#     def __init__(self, sid, snm, semail, sdept, sadr):  #init initializer
#         self.stud_id = sid
#         self.stud_name = snm
#         self.stud_email = semail
#         self.stud_dept = sdept
#         self.stud_address = sadr

# # x = int()
# # y = str()
# # s = Student()

# s1 = Student(101, "Harsh1", 'harsh1@gmail.com', 'CS', 'Pune1')
# s2 = Student(102, "Harsh2", 'harsh2@gmail.com', 'IT', 'Pune2')
# s3 = Student(103, "Harsh3", 'harsh3@gmail.com', 'CSE', 'Pune3')


# # id = "abcd"
# # s1 = Student("ABCD", "HArsh1, 'harsh1@gmail.com', 'CS', 'Pune1'")

# s4 = Student('a','b', 'c', 'd','e')



# class Student:
#     def __init__(self, sid, snm, semail, sdept, sadr='Mumbai'):  #init initializer
#         self.stud_id = sid
#         self.stud_name = snm
#         self.stud_email = semail
#         self.stud_dept = sdept
#         self.stud_address = sadr

# s1 = Student(101, "Harsh1", 'harsh1@gmail.com', 'CS')
# s2 = Student(102, "Harsh2", 'harsh2@gmail.com', 'IT', 'Pune2')


# *args  *kwargs


# def addition(*args):
#     print(args)

# addition()
# addition(1)
# addition(1,2)
# addition(10,20,30,)
# addition(10,20,30,40,50,60,70)
# addition(10,12,1524,154,21254,545,12,151,)


# def addition(x,y,*args):
#     print(x,y,args)

# # addition()
# # addition(1)
# addition(10,20,30)
# addition(10,12,1524,154,21254,545,12,151)

# **kwargs


# def addition(**kwargs):
#     print(kwargs)

# addition()
# addition(x=1, y=2)
# addition(x=1, y=2, z=3)


# def sub(*args):
#     print(args)

# sub()
# sub(1,2,3)
# sub(1,12,5,4,5,4,5,4,45,4,5,15,4,15,2)


# def mul(*args, **kwargs):
#     print(args)
#     print(kwargs)

# mul()
# mul(1,2,3, x=4, y=5)

# mul(1,2,3)

# mul(a=1, b=2, c=3, d=4,1,2,3)


# positional = isme position and sequence fix hota hai, and number of parameter bhi fix hote hai

# named = isme parameter name matter karte hai, number of paramater fix hote hai, position and sequesnce matter nhi karte 

# default = last to first initialization hota hai, jin parameter ki value default set hoti hai wo parameter mandatory nhi hote

# *args / artbitory --> isme hum zero se more paramter de sakte hai

# **kwargs / keyword argumets --> isme hum zero se more named parameter de sakte hai jo key : value pair form me hote hai.... hum inko nmaed parameter bhi bol sakte hai.



# def addition(*args, **kwargs):
#     print("args:", args)
#     print("kwargs:", kwargs)

# addition({1:100,2:200,3:300,4:400})

# addition(x = {1:100,2:200,3:300,4:400})



# class College:
#     pass

# class Subject:
#     pass

# class Dept:
#     pass

# class Proffessor:
#     pass