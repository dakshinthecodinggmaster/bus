# Write a Python program to implement Inheritance by 
# creating a Parent Class Vehicle with a constructor that has details like name, maximum speed, and mileage.
#  Then, create a Child Class Bus that inherits Class Vehicle. 
# Finally, showcase Inheritance to display the details of the Vehicle Bus named - School Volvo.

class Vechicle:
    def __init__ (self,name,maxspeed,milage):
        self.name=name
        self.maxspeed=maxspeed
        self.milage=milage
    def display(self):
        print("Hi my name is " ,self.name)
        print("My max speed is" ,self.maxspeed)
        print("My milage is" ,self.milage )

class bus(Vechicle):
    pass

b=bus("Volvo", 100000, 10)
b.display()