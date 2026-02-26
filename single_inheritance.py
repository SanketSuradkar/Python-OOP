# class person:
#     def __init__(self, name):
#         self.name = name 

# class employee (person):
#     def show_role(self):
#         print(f"{self.name} is an employee")

# e1 = employee("sanket")
# print("Name : ", e1.name)
# e1.show_role()   

class animal:
    def __init__(self,name):
        self.name = name 

    def speak(self):
        return "makes a sound"

class dog(animal):
    def bark(self):
        return "Woof! Woof!"

d1 = dog("tommy")

print(f"my dog name is {d1.name}", "and it ", d1.speak(), "and it also barks like ", d1.bark())