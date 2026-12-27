from abc import abstractmethod,ABC
from math import pi

class Shape(ABC):  #Abstract Class
    @abstractmethod  #Abstract method
    def area(self):
        pass
    @abstractmethod  #Abstract method
    def perimeter(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return pi*(self.radius*self.radius)
    def perimeter(self):
        return 2*pi*self.radius
class Rectangle(Shape):
    def __init__(self,lenght,width):
        self.lenght=lenght
        self.width=width
    def area(self):
        return self.lenght*self.width
    def perimeter(self):
        return 2*(self.lenght+self.width)

c=Circle(5)
rectang=Rectangle(4,5)

print(c.area())
print(c.perimeter())
print(rectang.area())
print(rectang.perimeter())
