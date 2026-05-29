
# 1. Inheritance
class Animal:
    def speak(self):
        return "Animal speaks"

class Dog(Animal):
    def speak(self):
        return "Dog barks"

d = Dog()
print(d.speak())


# 2. Encapsulation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

a = BankAccount(1000)
a.deposit(500)
print(a.get_balance())


# 3. Polymorphism
class Bird:
    def sound(self):
        return "Bird sound"

class Sparrow(Bird):
    def sound(self):
        return "Chirp"

class Crow(Bird):
    def sound(self):
        return "Caw"

birds = [Sparrow(), Crow()]
for b in birds:
    print(b.sound())


# 4. Class Method
class Student:
    school = "MIT"

    @classmethod
    def change_school(cls, name):
        cls.school = name

Student.change_school("Harvard")
print(Student.school)

