class Animal:
    def __init__(self, name, age):
        if type(age) is not int or age < 0:
            raise ValueError("возраст не может быть отрицательным или нецелым")
        self.name = name
        self.age = age

    def speak(self):
        return "Звук животного"
    

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return "Мяу"

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed
    
    def speak(self):
        return "Гав"
    

class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def voices(self):
        v = []
        for animal in self.animals:
            v.append(animal.speak())
        return v

zoo = Zoo()
zoo.add_animal(Cat("Мурка", 2, "рыжий"))
zoo.add_animal(Dog("Шарик", 4, "дворняга"))
zoo.add_animal(Dog("Барбос", 1, "овчарка"))
zoo.add_animal(Dog("Снежок", 5, "белый"))
print(zoo.voices())