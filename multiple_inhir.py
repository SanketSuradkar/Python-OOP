# class person:

#     def __init__(self, name):
#         self.name = name 

# class job:
#     def __init__(self, salary):
#         self.salary = salary

# class employee (person, job):
#     def __init__(self, name , salary):
#         person.__init__(self, name)
#         job.__init__(self, salary)

#     def details(self):

#         print(f"{self.name} earns {self.salary} per month")

# emp1 = employee("sanket", 50000)
# emp1.details()


class basecalss1:
    def fun(self):
        print("this is the first base class")

class basecalass2:
    def fun2(self):
        print("this is the second base class")

class derived (basecalss1, basecalass2):
    pass 

d1= derived()
d1.fun()
d1.fun2()
