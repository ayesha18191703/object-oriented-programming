class Bird:
    def __init__(self,colour,age):
        self.colour=colour
        self.age=age
    def display(self):
        print("Colour is",self.colour)
        print("Age is",self.age)
B1=Bird("green",3)
B1.display()

B2=Bird("red",5)
B2.display()