# class Emp:
#     def __init__(self, eid, enm, esal, edept):
#         self.emp_id = eid
#         self.emp_name = enm
#         self.emp_sal = esal
#         self.emp_dept = edept

# e1 = Emp(101, 'Harsh', '25000', 'Developement')
# e2 = Emp(102, 'Harsh1', '30000', 'Testing')
# e3 = Emp(103, 'Harsh2', '35000', 'Management')




class Employee:
    def __init__(self, eid, enm, esal, role, dept):
        self.emp_id = eid
        self.emp_name = enm
        self.emp_salary = esal
        self.emp_role = role
        self.emp_dept = dept

    def __str__(self):
        return f'''{self.__dict__}'''
    
    def __repr__(self):
        return str(self)

# e1 = Employee(eid = 101, enm = "Harsh", esal = 20000.50, role = "SE", dept="IT") 


employee_list = []

def take_input_from_user():
    eid = int(input("ENter the Employee id : "))
    enm = input("ENter employee name : ")
    esal = float(input("enter employee SAlary : "))
    role = input("enter Employee role : ")
    dept = input("enter employee department : ")

    e1 = Employee(eid=eid, enm=enm, esal=esal, role=role, dept=dept)

    employee_list.append(e1)

# def write_data_into_file():
#     value = "this is python programming language... "
#     file = open('sample.txt', 'w')
#     for emp in employee_list:
#         file.writelines(str(emp.__dict__) + '\n')
#     print("fucntion execution completed")

# def write_data_into_file():
#     with open('sample.txt', 'a') as file:
#         for emp in employee_list:
#             file.writelines(str(emp.__dict__) + "\n")
#     print("fucntions execution completed....")

# def read_data_from_file():
#     file = open('sample.txt', 'r')
#     all_lines = file.readlines()
#     for line in all_lines:
#         print(line)


# if __name__ == '__main__':
#     for item in range(2):
#         take_input_from_user()
#     write_data_into_file()
#     print(50 * '-')
#     read_data_from_file()


    # while True:
    #     take_input_from_user()
    #     choice = input('do you want to continue (yes/no): ')
        
    #     if choice.lower() in ['n','no']:
    #         break

    # print('Here is the list of employees...',employee_list )




# mode of file-->

# 1. r ---> read --> file should be present---> default
# 2. w ---> write --->   its create always new file,, if file is already present then it overrrite on it...

# 3. a --> append --> if file is present then append---> if not then create---> safest mode
#  4. r+ --> write + read ---> file file should be present --> us file read + wrie 

# 5. w + ---> write + read --> always new file create --> read +write dono kar sakte hai ...

# 6. a + -->  ye append -->  ZeroDivisionError

# 7. x --> if file is present then showing error, if not creates new file..



# if __name__ == '__main__':
# print("hi")


# a.py   --> class student,  __name__
# b.py ---> from a import student__name__
# c.py --->__name__

# a.py __name__  run this file --> __main__
# b.py __name__
# c.py __main__


# if __name__ == '__main__':
#     print("hi")




# txt, json, csv,execl, pdf 

# by deafault support txt, json, csv..

# excel aur pdf ---> --> third partty libraries...

# dict --> number, str , boolan  can be a key 

# json---> str as key only
# "key":"value"



# {
#  "A":100,
#  1 : 100     dict
# }

# {
#     "A": 123,
#     'B': 100   dict
# }

# {
#     "A": 123,
#     "B": 100     json + dict
# }

# csv --> 101,"harsh", "it", True