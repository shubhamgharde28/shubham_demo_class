# looping concept-->

# 1. selective
# 2. iterative
# 3. transfer statement



# 1. selective
# marks --->  pass / fail 

# if marks >= 40:
#     pass

# else:
#     fail

# decision making statements 


# 2. iterative--->
# aisa code jo tabtak execute hota rahe jabtak koi condition true ho


# for loop aur while loop 

# switch   ---> python me not allowed

# if elif else 



# break 
# continue
# return
# exit
# raise
# pass
# yield


# num = int(input("enter a number:"))

# print(num, type(num))
# values = []
# for item in range(num):
#     pass



import random 

# def iterate_number_of_times():
#     num = int(input("enter a number:"))

#     # print(num, type(num))
#     values = []
#     for item in range(num):
#         x = random.randint(1,100)
#         values.append(x)

#     print(values)

# iterate_number_of_times()

# local variable --> variable is accessible within that function only... can i say that the limited scope to that function...


# global variable --> variable is accessible throughout the program... can i say that the unlimited scope throughout the program... variable is accessible outside the function also...

# return  --->

# def iterate_number_of_times():
#     num = int(input("enter a number:"))

#     # print(num, type(num))
#     values = []
#     for item in range(num):
#         x = random.randint(1,100)
#         values.append(x)

#     return values

# result = iterate_number_of_times()
# print(result)


# def iterate_number_of_times():
#     num = int(input("enter a number:"))

#     if num <= 0:
#         return "Invalid Input"

#     values = []
#     for item in range(num):
#         x = random.randint(-100,100)

#         if x <= 0:
#             return values
#         values.append(x)

#     return values

# result = iterate_number_of_times()
# print(result)




# --->  break -->  this keyword is use to break to loop not any conditon/statement..

# def m1():
#     for item in range(10):
#         if item == 3:
#             break
#     print("m1 completed", item)
#     return "xxxxx"

# r1 = m1()
# print(r1)


# m1 completed, 0
# m1 completed, 1
# m1 completed, 2

# for loop stop 

# for item in range(10):
#     for x in range(5):
        # if item  == 2:
        #     break
        # print(item,x)


# outer loop ---> 1
#     inner loop --> 5

# 10*5 = 50


# item 0
#     x 0 1 2 3 4

# item 2
#     x 0 1 2 3 4

# item 3
#     x 0 1 2 3 4

# item 4
#     x 0 1 2 3 4


# if item  == 2:
#     break


# item 0
#     x 0 1 2 3 4

# item 2
#     x 0 1 2 3 4

# item 3
#     breakpoint



# for item in range(5):
#     for x in range(5):
#         if x == 3:
#             break
#         print(item, x, end="\t\t")

#     print()

'''
0 0             0 1             0 2             0 3             0 4
1 0             1 1             1 2             1 3             1 4
2 0             2 1             2 2             2 3             2 4
3 0             3 1             3 2             3 3             3 4
4 0             4 1             4 2             4 3             4 4

'''

# continue --->

# ye apke loop ko kabhi break nhi hone deta,,, instead wo for loop ke andar chala jayega..

# cuurent iteration ko skip karta hai

# def m1():
#     for item in range(10):
#         if item == 3:
#             print(f"skipping item {item}")
#             continue
#         print("m1 completed", item)
#     return "xxxxxxx"
# print(m1())


# def m1():
#     for item in range(10):
#         if item == 3:
#             print("breaking the loop: ", item)
#             break
# print(m1())


# def m1():
#     for item in range(10):
#         if item == 3:
#             print(f"Item {item} is encountered, existing the fucntion")
#             return
#     print("m1 completed")
#     return "xxxxx"
# print(m1())


# def m1():
#     for ...
#         for ... 
#             for ... 
#                 for ...
#                     break


# def m1():
#     for ...
#         for ... 
#             for ... 
#                 for ...
#                     continue


# def m1():
#     print("inside function m1...started")
#     for item in range(10):
#         for x in range(5):
#             if x == 3:
#                 break
#             print(item, x)
#     print("inside function.. completed")

# x = m1()
# print("x: ", x)



# exit  ---> it stops directly the python process...

# the exit() fucntion is used to terminate a program, 


# import sys


# if True:
#     print("existing the program")
    

# print("this will not be printed1")


# print("this will not be printed2") 


# print("this will not be printed3")


# sys.exit()


# raise ---> 

# it is used to trigger the exception ,, it is often used for the error handling or custom validation


# def divide(a,b):
#     if b==0:
#         raise ValueError("Division by zero is not allowed")
#     return a / b

# try:
#     print(divide(10,5))
# except ValueError as e:
#     print("caught an exception: ", e)



# yield -->  iterator and decorator 

# is is used in generator function to return a value without existing the fucntion. the fucntions state is saved allowing it to resume from where it left off.


# def generate_numbers():
#     for i in range(1,4):
#         yield i

# gen = generate_numbers()
# for number in gen:
#     print(number)


# pass --->

# for i in range(3):
#     if i == 1:
#         pass

#     else:
#         print(i)





# keyword          purpose
# break                   exits the loop immediatly
# continue                skip the current iteration of a Loop 
# return                  exits a function and optionally return a value 
# exit                    terminate the program
# raise                   trigger a Exception
# pass                    place holder that does nnothing 
# yield                   return a value and saves a function state ..