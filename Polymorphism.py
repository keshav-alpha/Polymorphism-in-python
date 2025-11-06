#Polymorphism
#Program 1
class Animal:
    def sound(self):
        print("Some generic sound")

class Cat(Animal):
    def sound(self):
        print("Meow!")        

a=Animal()
c=Cat()
a.sound()
c.sound()

#Program 2
#(Polymorphism-Method Overriding)
class Animal:
    def sound(self):
        print("Animal makes sound") 
class Dog(Animal):
    def sound(self):
        print("Dog barks")  
class Cat(Animal):
    def sound(self):
        print("Cat meows")
def make_sound(animal):
    animal.sound()
d = Dog()
c = Cat()
make_sound(d)
make_sound(c)

#Program 3
#(Polymorphism-Function with different objects)
class English:
    def greet(self):
        return "Hello"
class Spanish:
    def greet(self):
        return "Hola"
def welcome(greeter):
    print(greeter.greet())
e1 = English()
s1 = Spanish()  
welcome(e1)
welcome(s1)
