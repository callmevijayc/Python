class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal."    

class Dog(Animal):
    def __init__(self, name, color):
        super().__init__(name)  # Call the constructor of the parent class
    def speak(self):
        return "Woof!"  
class Cat(Dog):  
    def __init__(self, name, place):
        super().__init__(name, "gray")  # Call the constructor of the parent class
        self.place = place


    def speak(self):
        return "Meow!"
    
class Bird( Dog,Animal):
    def __init__(self, name, color):
        super().__init__(name, "gray")  # Call the constructor of the parent class
        self.color = color

    def speak(self):
        return "Chirp!"

dog = Dog("Buddy","red")
cat = Cat("Whiskers","domestic")
bird = Bird("Tweety","yellow")
print(dog.name)
print(dog.speak())
print(cat.name)
print(cat.speak())
print(bird.name)
print(bird.speak())
 