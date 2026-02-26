# =====================
# Encapsulation is about protacting data inside a class 
''' It mean keeping the data and the method inside a class, by controllong how the
 data is accessed from outside the class'''
#   (__) used to make a variable private
'''
class Person:
    def __init__(self, name , age):
        self.name = name 
        self.__age = age  # private variable

p1 = Person('sanket', 23)

print(p1.name)
print(p1.__age)  # this will give an error because age is private variable
'''

#== accessing a privatevariable.
'''
class Person:
    def __init__(self, name, age):
        self.name = name 
        self.__age = age

    def getage(self):
        return self.__age 

p1 = Person ("sandy", 22)

print(p1.name)
print(p1.getage())  # accessing private variable using a public method
'''

# using setter peroperty to channge the value of private variable 

class Person :
    def __init__(self, name , age ):
        self.name=name
        self.__age = age 

    def getage(self):
        return self.__age
    
    def setage(self, age):
        if age > 0:
            self.__age = age 
        else:
            print("enter proper age")

p1 = Person("jim morrison", 27)

print(p1.getage())

p1.setage(24)
print(p1.getage())