
class Car(object):
    '''This is a class to be used to collect and display data about the car manufacturer and its different models'''

    #paramterirzed constructor
    def __init__(self,car_brand,car_model):
        self.car_brand=car_brand
        self.car_model=car_model

    # instance get method - to get the details about the car model
    def get_car_details(self,car_variant,car_price,car_miles,car_condition):
        self.car_variant = car_variant
        self.car_price = car_price
        self.car_miles=car_miles
        self.car_condition=car_condition
        

    # instance show or display method
    def show_car_details(self):
        print("=================")
        print(f"All the detaisl of the car brand {self.car_brand} are: ")
        print("Car brand is : ",self.car_brand)
        print("Car Model is : ",self.car_model)
        print("Car Variant is : ",self.car_variant)
        print("Car price is : ",self.car_price)
        print("Miles on the car are : ",self.car_miles)
        print("Condition of the car is : ",self.car_condition)


#    def get_car_details(self,car_variant,car_price,car_miles,car_condition):


c1=Car("Audi","Q5")
c1.get_car_details("v6",45900,0,"new")
c2=Car("BMW","X5")
c2.get_car_details("v4",55900,245,"USED")
c3=Car("Merc","C1")
c3.get_car_details("v8",55000,12356,"used")


print("======All the car details=====")
c1.show_car_details()
c2.show_car_details()
c3.show_car_details()

# x=5
# print(type(x)) # that 5 is an object of class int.