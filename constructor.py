'''
object creation and object deletion
object creation is done by calling a constructor method which is dunder method or super method or internal instance method called __init__(self) - create the object - simply means this will assign that physical memroy address to the object.

'''


class Employee():
    '''Doc string'''

    emp = "Employee data" # class variable

    # constructor is ALWAYS the first method inside your class
    # and it is also an instance method- any method that has the first parameter as self.
    # All the static data that never changes goes in constructor.
    def __init__(self,emp_name,emp_no,emp_age):
        # emp_name = "john" # local varaibale
        # emp_no=1234
        # emp_age=45 # consider it as dob
        print("I am in constructor method")
        self.emp_name=emp_name # creating a new self or instance variable called self.emp_name
        self.emp_no=emp_no
        self.emp_age=emp_age

    #instance method - show details
    def show_emp_details(self):
        print("This is the show details method of the class Employee for ",self.emp_name)
        print("Employee name is : ",self.emp_name)
        print("Employee number is : ",self.emp_no)
        print("Employee age is : ",self.emp_age)

#Employee() 
# name1=input("Enter the name ")
# age1=int(input("Enter the age "))
# emp_no1=int(input("Enter the no "))
# e1=Employee(name1,age1,emp_no1)  

e1=Employee("John",1234,45)  
e2=Employee("Mark",3456,34)


e1.show_emp_details()
print("=============")
e2.show_emp_details()