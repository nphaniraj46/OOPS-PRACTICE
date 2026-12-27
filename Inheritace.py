class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def info(self):
        return f'brand is {self.brand} and speed can go upto {self.speed}'
    
class Car(Vehicle):
    def __init__(self,brand,speed,doors):
        #self.brand=brand
        #self.speed=speed
        self.doors=doors
        super().__init__(brand,speed) #here we are using this super for accessing this parent calss methods
        #This will execute brand and speed from this car object input you can see that we are passing it
    def info(self):


        return super().info() + f' and having the {self.doors} doors' #we can add text like this as well

    
c1=Car('Toyota',200,4)

class ElectriCar(Car):
    def __init__(self,brand,speed,doors,battery):
        self.battery=battery
        super().__init__(brand,speed,doors)
    def info(self):
          return super().info()+ f' and having battry percentage of {self.battery}' 

class ElectricCar2(ElectriCar):
    def __init__(self,brand,speed,doors,battery,battery_type):
        self.battery_type=battery_type
        super().__init__(brand,speed,doors,battery)

print('-'*100)
print(c1.info())
print('-'*100)
print(c1.brand)
print(c1.speed)
print(c1.doors)

e1=ElectriCar('Tesla',250,4,75)

print(e1.brand)
print(e1.battery)
print('-'*100)
print(e1.info())
print('-'*100)

print(c1.__dict__)
print(e1.__dict__)

ev2=ElectricCar2('BYD',250,4,75,'Lithium Ion Battery')

print(ev2.battery_type)
print(ev2.brand)


v1=Vehicle('Tesla123',250)

print(v1.info())