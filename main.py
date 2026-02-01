class Animal:
    def sound(self):
        raise NotImplementedError


class Dog(Animal):
    def sound(self):
        return "🐶 Vov vov"


class Cat(Animal):
    def sound(self):
        return "🐱 Miyov"


animals = [Dog(), Cat()]
for a in animals:
    print(a.sound())
