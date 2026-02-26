# class car:
#     def __init__(self,brand,model):
#         self.brand= brand
#         self.model= model
#     def move(self):
#         print("Drive!")

# class boat:
#     def __init__(self,brand, model):
#         self.brand= brand
#         self.model= model
#     def move(self):
#         print("sailing!")
    
# class plane:
#     def __init__(self, brand, model):
#         self.brand= brand
#         self.model= model
#     def move(self):
#         print("Flying")

# c= car("ford","mustang")    
# b= boat("sea", "ways")
# p= plane("boing","417")

# for x in (c,b,p):
#     x.move

# ===================== class inheritance polymorpahism============
class vehical:
    def __init__(self,brand,model):
        self.brand= brand
        self.model= model
    def move(self):
        print("move!")

class car(vehical):
    pass
    
class boat(vehical):
    def __init__(self,brand, model):
        self.brand= brand
        self.model= model
    def move(self):
        print("sailing!")
    
class plane(vehical):
    def __init__(self, brand, model):
        self.brand= brand
        self.model= model
    def move(self):
        print("Flying")

c= car("ford","mustang")    
b= boat("sea", "ways")
p= plane("boing","417")

for x in (c,b,p):
    print(x.brand)
    print(x.model)
    x.move()