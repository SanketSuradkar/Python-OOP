# class person:
#     def __init__(self, name ):
#         self.name = name 

# class employee(person):
#     def role(self):
#         print(f"{self.name} is an employee")

# class manager(employee):
#     def deptr(self, dept ):
#         print(f"{self.name} is a manager and the role is {dept}")

# m = manager ("Alice in the wonderland")
# m.role()
# m.deptr("bob the builder")

class livingthing:
    alive = True 

class animal (livingthing):
    def eat(self):
        print("eating")

class Dog(animal):
    def bark (self):
        print("barking")
d1 = Dog()
d1.eat()
d1.bark()

        
