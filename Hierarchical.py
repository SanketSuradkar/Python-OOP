# class person :
#     def __init__(self, name ):
#         self.name = name 

# class employee(person):
#     def role(self):
#         print (self.name , "is an employee and the role is developer")

# class Intern(person):
#     def role(self):
#         print (self.name , "is an intern and the role is trainee")

# a = employee ("sanket")
# a.role()

# b= Intern("sandy")
# b.role()

# ================= Hierarchical Inheritance =====================

class animal :
    def __init__(self,name):
        self.name = name 

    def speak(self):
        pass 

class Dog (animal):
    def speak(self):
        return f"{self.name} says Woof! Woof!"

class cat (animal):
    def speak(self):
        return f"{self.name} says mew mew "

d= Dog("kutta")
c = cat ("billi")

print(d.speak())
print(c.speak())