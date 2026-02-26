'''
class Outer:
    def __init__(self):
        self.name = "outer class"

    class inner:
        def __init__(self):
            self.name = "inner class"

        def display(self):
            print("this is a inner class")

outer= Outer()

print(outer.name)
'''
# accessing innner class from outside 
'''
class Outer:
    def __init__(self):
        self.name = "class Outer"

    class Inner:
        def __init__(self):
            self.name = "Inner Class"
        
        def display (self):
            print("this is inner class method ")

outr = Outer()
inner = outr.Inner()
inner.display()
'''

# accessing the outer calss from inner class
'''
class Outer:
    def __init__(self):
        self.name = "Outer class"

    class Inner:
        def __init__(self, outer):
            self.outer = outer

        def display(self):
            print(f"outer class name is {self.outer.name}")

outer = Outer()
inner = outer.Inner(outer)
inner.display()
'''
#creating a multiple inner classses
class Computer:
    def __init__(self):
        self.cpu = self.CPU()
        self.ram = self.RAM()
        
    class CPU:
        def process(self):
            print("Processing data...")

    class RAM:
        def store (self):
            print("storing data...")

computer = Computer()
computer.cpu.process()
computer.ram.store()