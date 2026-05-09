# Methods in python --->


# 1. instance method
# 2. class method
# 3. static method

# pass  ----->
# agar mere pass koi fucntion hai but uska implementaion code mere pass abhi ke liye nahi hai, but withot an error mujhe code run krna hai to pass keyword use hota hai

class Student:

    def __init__(self):
        pass

    def __str__(self):
        pass

    def __repr__(self):
        pass


    # 1. instance method
    def m1(self):    # instance method
        pass

    # 2. class method
    @classmethod
    def m2(self):    # class method    self --->cls
        pass


    @classmethod    #---> this is the decorator
    def m2(cls):    # class method    self --->cls
        pass


    # 3. static method    ---> thire is no reserverd parameter, 
    @staticmethod
    def m3():
        pass


s1 = Student()
s1.m1()    #--->  object_refference.m1

s1.m2()   #----> clasname.methodname
#Student.m2()

s1.m3()   #---> classname.methodname




class Sample:

    def m1(self):
        pass

    def m2(self):
        pass

    @staticmethod
    def m3():
        pass

Sample.m3(100)   #--> static method me call krte time parameter pass karna compulsory hai


# instace ---> current object ka refference ---> specific to object 




# in method or function ---> writing a bussiness logic


# factory method


# in staticmethod and classmethod  ---> common ode for all object 