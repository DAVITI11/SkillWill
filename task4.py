
from abc import abstractmethod, ABC

class Animal(ABC):

    def __init__(self, name, age, weight, height, color):
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height
        self.color = color

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    def sleep(self):
        print(f"{self.name} is sleeping")

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Weight: {self.weight}, Height: {self.height}, Color: {self.color}"


class Dog(Animal):

    def make_sound(self):
        print("Woof Woof!")

    def eat(self):
        print(f"{self.name} is eating bones")


class Cat(Animal):

    def make_sound(self):
        print("Meow Meow!")

    def eat(self):
        print(f"{self.name} is eating fish")


class Lion(Animal):

    def make_sound(self):
        print("Roar!")

    def eat(self):
        print(f"{self.name} is eating meat")


dog = Dog("Rex", 3, 15, 50, "Brown")
cat = Cat("Mimi", 2, 5, 25, "White")
lion = Lion("Simba", 5, 190, 120, "Yellow")

print(dog)
dog.make_sound()
dog.eat()
dog.sleep()

print(cat)
cat.make_sound()
cat.eat()
cat.sleep()

print(lion)
lion.make_sound()
lion.eat()
lion.sleep()

# self არის პარამეტრი რომელიც მიუთითებს იმ ობიექტზე რომელზეც ხდება მეთოდის გამოძახება 
# self საშუალებით შეგვიძლია მივწვდეთ  იბიექტის ატრიბუტებსა და მის მეთოდებს 
# მაგ:
# class Animal:
#     def __init__(self, name):
#         self.name = name