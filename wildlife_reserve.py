from abc import ABC, abstractmethod


# 1. ABSTRACTION
class Animal(ABC):

    def __init__(self, name, health=100):
        self.name = name
        self.__health_level = health

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    # 2. ENCAPSULATION
    @property
    def health(self):
        return self.__health_level

    @health.setter
    def health(self, value):
        if 0 <= value <= 100:
            self.__health_level = value
        else:
            print("Invalid health! Enter between 0 and 100.")


# 3. INHERITANCE
class Lion(Animal):

    def _init_(self, name, mane_size, health=100):
        super().__init__(name, health)
        self.mane_size = mane_size

    def make_sound(self):
        print(self.name, "roars: Roarrr!")

    def eat(self):
        print(self.name, "eats meat.")
        # Elephant Class
class Elephant(Animal):

    def __init__(self, name, tusk_length, health=100):
        super().__init__(name, health)
        self.tusk_length = tusk_length

    def make_sound(self):
        print(self.name, "trumpets: Paaaw!")

    def eat(self):
        print(self.name, "eats vegetation.")


# Giraffe Class
class Giraffe(Animal):

    def __init__(self, name, neck_length, health=100):
        super().__init__(name, health)
        self.neck_length = neck_length

    def make_sound(self):
        print(self.name, "makes a humming sound.")

    def eat(self):
        print(self.name, "eats leaves.")


# Polymorphism
def daily_routine(animals_list):

    print("\n===== DAILY ANIMAL ROUTINE =====")

    for animal in animals_list:
        print("\nAnimal Name:", animal.name)
        animal.make_sound()
        animal.eat()
        print("Health Level:", animal.health)


# Main Program
if __name__ == "__main__":

    lion1 = Lion("Simba", "Large")
    elephant1 = Elephant("Dumbo", 2.5)
    giraffe1 = Giraffe("Gerry", 6)

    animals = [lion1, elephant1, giraffe1]

    print("===== HEALTH UPDATE =====")

    lion1.health = 85
    print("Simba's updated health:", lion1.health)

    lion1.health = 120

    print("\n===== PRIVATE ATTRIBUTE TEST =====")

    try:
        print(lion1.__health_level)
    except AttributeError:
        print("Private health cannot be accessed directly!")

    daily_routine(animals)

    print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")