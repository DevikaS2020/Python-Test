# Object Oriented - Class Functions
'''
class Person:
    dept="comp"
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def getAge(self):
        return self.age



p1=Person('Emily',25)
print(p1.name)
print("Age: ",p1.getAge())
print(p1.dept)

'''
import math as m
class Circle:
    def __init__(self,radius):
        self.radius=radius

    def getArea(self):
        return (m.pi*self.radius*self.radius)

    def getPerimeter(self):
        return (2*m.pi*self.radius)


c1=Circle(5)
print(c1.getArea())
print(c1.getPerimeter())






  