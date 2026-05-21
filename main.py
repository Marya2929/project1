class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def meow(self):
        print("Мяу!")

    def info(self):
        print(f"Имя: {self.name}, возраст: {self.age}")


cat1 = Cat("муся", 3)
cat1.info()

class Animal:
    def __init__(self, animal_type):
        self.animal_type = animal_type

    def voice(self):
      print(f"Это {self.animal_type}!")

animal = Animal(input('Что за зверь: '))
animal.voice()

