# parent class animal 

class animal:
    def __init__(self, name ):
        self.name = name 

    def info(self):
        print ("animal name is " , self.name)

    
#  child class : dog 

class dog (animal):
    def __init__(self, name , breed):
        super().__init__(name)          #calling of the parent constructor 
        self.breed = breed 
    
    def details(self):
        print ("Dog name is " , self.name , "the dog breed is ", self.breed)

d1 = dog("tommy", "pitbull")
d1.info()
d1.details()


        