# class person:
#     def __init__(self,name):
#         self.name = name 

# class employee(person):
#     def role(self):
#         print(f"{self.name} is an employee")

# class project:
#     def __init__(self, projectname):
#         self.projectname = projectname

# class teamlead(employee, project):
#     def __init__(self, name , projectname):
#         employee.__init__(self, name)
#         project.__init__(self, projectname) 

#     def details(self):
#         print("name is ", self.name, "and project name is ", self.projectname)

# a= teamlead("jim","AI devloper")
# a.role()
# a.details()
       
# ================================

# class animals:
#     def speak(self):
#         print("animals speaks")

# class mammal(animals):
#     def give_birth(self):
#         print("mallal gives birth")

# class birds(animals):
#     def lay_eggs(self):
#         print("birds lays eggs")

# class platypus(mammal, birds):
#     pass 

# p= platypus()
# p.speak()
# p.give_birth()
# p.lay_eggs()


# ==============================

class vehical:
    def move(self):
        print("vehicals moves")

class car(vehical):
    def drive(self):
        print("cars drives")

class boat(vehical):
    def float(self):
        print("boat float at sea")

class hybrid_v(car, boat):
    def hybrid(self):
        print("both sail and drive")


a= hybrid_v()
a.move()
a.drive()
a.float()
a.hybrid()