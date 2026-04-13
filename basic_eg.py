

def Person():
    print("I am in the function Person")


# This class defines data about the Person
class Person():
    # doc string - has to be the first thing inside the class. This is per the coding standards. give a brief about the class
    '''This class talks about the Person data and methods around it.
        This is the second line in the multi doc string of the class
        To use this class, you have to first instantiate an object of this class.
        It has some class variables, and a speak method which does this......
    '''
    #class variables
    name = "john"
    age = 45
    country = "USA"

    #instance method. self is another instance.

    def speak(self):
        a=10 # local variable
        print(a)
        print ("I am in the speak method of the class person",a)

# create the object to instantiate the class.
#print(Person()) #<__main__.Person object at 0x10188ef90>

# instance reference
person_obj_ref = Person()

person_obj_ref.speak()

# outside the class, and you access class variables, then use Classname. notation
print(Person.name,"lives in ",Person.country,"and his age is ",Person.age)
print(person_obj_ref.name,"lives in ",person_obj_ref.country,"and his age is ",person_obj_ref.age)
# python allows this - that you can access class variables outside the class, using the object reference.



#print(Person.__doc__)