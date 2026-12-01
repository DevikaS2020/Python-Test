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


class Course_info:

    collegeName="Sarswati College of Engineering"
    def __init__(self,c_name,dur):
        self.course_name=c_name
        self.duration=dur

    def showInfo(self):
        return f'My Course is : {self.course_name} of duration {self.duration} months at {py.collegeName}'


py=Course_info('Python Web Computing',1)
ja=Course_info('Java Full Stack',2)
we=Course_info('Web Computing',3)

print(py.showInfo())
print(ja.showInfo())
print(we.showInfo())


class Banking_Account:

    def __init__(self,account,balance):
        self.account=account
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount


    def check_balance(self):
        return f"Current Balance is : {self.balance}"


b1=Banking_Account(10000,2000)
b1.deposit(200)
print(b1.check_balance())


class Calculation:

    def __init__(self,a,b):
        self.a=a
        self.b=b

    def addition(self):
        return self.a+self.b

    def subtraction(self):
        return self.a-self.b

    def multiplication(self):
        return self.a*self.b

    def division(self):
        return self.a/self.b

c1=Calculation(20,10)
print("Addition : ",c1.addition())
print("Subtraction : ",c1.subtraction())
print("Multiplication : ",c1.multiplication())
print("Division : ",c1.division())



import math
class Shape:
    def cal_area():
        pass

    def cal_peri():
        pass


class Circle(Shape):
    def __init__(self,r):
        self.r=r

    def cal_area(self):
        return math.pi*self.r*self.r

    def cal_peri(self):
        return math.pi*2*self.r


c=Circle(7)
print("Area of Circle: ",c.cal_area() )
print("Perimeter of Circle: ",c.cal_peri())



class Animal():
    def legs():
        pass
    def getName():
        pass

class Dog(Animal):

    def __init__(self,name,leggs):
        self.name=name 
        self.leggs=leggs

    def getName(self):
        return self.name
   
    def legs(self):
        return self.leggs

d=Dog("Tommy",4)
print(f"Name of my dog is {d.getName()}, it has {d.legs()} number of legs")




class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print("Shravani works in ",c_name)

emp=Employee()
emp.info()


    
class Vehicle():
     def Vehicle_info(self):
         print("In vehicle class")

class Car(Vehicle):
    def Car_info(self):
        print("In Car Class")

class Sports_car(Car):
    def Sports_info(self):
        print("In sports car class")

s_car=Sports_car()
s_car.Vehicle_info()
s_car.Car_info()
s_car.Sports_info()

'''

class Mother():
     def mother_info(self):
         print("In mother class")

class Father():
    def father_info(self):
        print("In father Class")

class Child(Father,Mother):
    def child_info(self):
        print("In child class")

s=Child()
s.mother_info()
s.father_info()
s.child_info()



class Person:
    def person_info(self, name, age):
        print('Inside Person class')
        print('Name:', name, 'Age:', age)

# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print('Inside Company class')
        print('Name:', company_name, 'location:', location)

# Child class
class Employee(Person, Company):
    
    def _init_(self,name, age,company_name, location,salary,skill):
        self.name = name
        self.age = age
        self.company_name = company_name
        self.location = location
        self.salary = salary
        self.skill = skill
        
    def Employee_info(self):
        print('Inside Employee class')
        print('Salary:', self.salary, '\tSkill:', self.skill)

    def I

emp = Employee("izumi",21,"Riot","Mumbai Server","0VP","skill issue")
emp.Employee_info()

class Vehicle: #parent1
    def info(self):
        print("This is Vehicle")

class Car(Vehicle): #child 1
    def car_info(self, name):
        print("Car name is:", name)

class Truck(Vehicle):#child 2
    def truck_info(self, name):
        print("Truck name is:", name)

obj1 = Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2. info()
obj2. truck_info('Ford')
















  
