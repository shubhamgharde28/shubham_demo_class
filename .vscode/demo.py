from file_handling_python import *

if __name__ == '__main__':
    while True:
        take_input_from_user()
        choice = input('do you want to continue (yes/no): ')

        if choice.lower() in ['n', 'no']:
            break
    
    print('heare is the list of employee...', employee_list)