# Initialize the class with a constructor
# class MyClass:
#     def __init__(self, name , age ):
#         self.name = name 
#         self.age = age 

# # Create an instance of the class
# p1 = MyClass("sanket", 22)

# print(p1.name)
# print(p1.age)


# creating a class with the init function 
# class person:
#     def __init__(self, name , age):
#         self.name = name 
#         self.age = age 

#     def greet(self ):
#         print ("hello my anem is", self.name)

# p2 = person("sandy", 21)
# p2.greet()

#  accessing multiple propertyes using self function 
# class car:
#     def __init__(gadi, brand , model , year ):
#         gadi.brand = brand 
#         gadi.model = model
#         gadi.year = year
#     def carinfo(gadi):
#         print ("car brand is", gadi.brand)
#         print ("car model is", gadi.model)
#         print ("car year is" , gadi.year)
#         print("car brand is " , gadi.brand , "car model is " , gadi.model , "car year is " , gadi.year)
#         print(f"{gadi.brand} {gadi.model} {gadi.year}")

# c1 = car("ford", "mustang", 1964)
# c2 = car ("toyato", "supra", 1980)
# c1.carinfo()
# c2.carinfo()


# =======================calling one method form another method using self ==========
class greet:
    def __init__(self, name):
        self.name = name 

    def welocme (self):
        return "Helllo " + self.name

    def greetuser(self):
        message = self.welocme()

        print(message , "welcome to the camp burger ")

g1 = greet("sandy")
g1.greetuser()
