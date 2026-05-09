# variable ---> it is a container where we can the values or data...

# 1. local variable
# 2. global variable
# 3. nonlocal variable

# 1. local variable
# it is a variable ,, use only inside the funcion, cannot access outside finction

# def my_func():
#     x = 10     #---> local variable
#     print("the value of x : ", x)
# my_func()

# print(x)    #---> ouside the function   ---> error


# 2. global variable  ---> it is define outside the funtion and use anywhere in the program

# y = 20

# def my_func():
#     print("this is a global variable: ", y)

# my_func()

# print("global variable calling outside the function: ", y)



# z = 30

# def changing():
#     global z
#     z = 50
#     print("this is the value of global variable : ",z)
# changing()
# print("global variable calling outside the function: ", z)


# 3. nonlocal variable ---> it is defined with the nested fucntion,,  it is accecible to change outer variable 


# def outer_func():
#     a = 5

#     def inner_func():
#         nonlocal a
#         a = 10
#         print("changing in inner function : ", a)
#     inner_func()
#     print("changing in outer function : ", a)
# outer_func()



# class and instance 

num = 10   #--->   global variable
class Book:

    x = 100    #--->  class type/level variable
    def __init__(self, bid, bnm, bpr, bauth, bqty, bpub):
        self.book_id = bid
        self.book_name = bnm
        self.book_price = bpr
        self.book_auther = bauth
        self.book_qty = bqty
        self.book.publication = bpub

        num = 10    #--- local variable


    def __str__(self):
        return f'''{self.__dict__}'''
    
    def __repr__(self):
        return str(self)
    
b1 = Book(bid = 101, bnm = 'python', bpr= 275.4, bauth= ['ABCD','PQRS'], bqty= 34 , bpub= 'xxx')


Book.v1 = 100




class Book:

    x = 100    #--->  class type/level variable
    def __init__(self, bid, bnm, bpr, bauth, bqty, bpub):
        # self.book_id = bid   bid---> local variable
        #                         book_id ---> instance variable



b1 = Book(bid = 101, bnm = 'python', bpr= 275.4, bauth= ['ABCD','PQRS'], bqty= 34 , bpub= 'xxx')

# b1 --> global


# variable
# global
# local
# nonlocal
# class
# instance

# statement level   ---> not in use


global ---> define krne ke 2 tarike
1. at module level variable define krdo
2. inside the fucntion with global keyowrd
    

local ---> inside the fucntion / method


non-local --->   to provide the wirte access to the nearest local variable ---> iske liye humko inner function jarurui hota hia


class/ instance --> iski position kabhi fix nhi ho saktui ... uske call karne ke tarike se use kr skte hai... eg.  class.varibale,   self.variable