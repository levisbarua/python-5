# Base Class: Smartphone
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # battery percentage

    def call(self, contact):
        print(f"📞 Calling {contact} from {self.brand} {self.model}...")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"🔋 {self.brand} {self.model} charged to {self.battery}%")

# Subclass: Gaming Smartphone (Inheritance)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery, gpu_power):
        super().__init__(brand, model, battery)  # Call parent constructor
        self.gpu_power = gpu_power

    def play_game(self, game):
        if self.battery > 10:
            print(f"🎮 Playing {game} on {self.brand} {self.model} with GPU {self.gpu_power}!")
            self.battery -= 10
        else:
            print("⚠️ Battery too low to play games!")

# Example Usage
phone1 = Smartphone("Samsung", "Galaxy S23", 50)
phone1.call("Alice")
phone1.charge(30)

gaming_phone = GamingSmartphone("Asus", "ROG 7", 80, "Adreno X3")
gaming_phone.play_game("PUBG Mobile")
gaming_phone.charge(15)


# Base Class
class Animal:
    def move(self):
        pass  # Abstract action

# Subclasses with polymorphism
class Dog(Animal):
    def move(self):
        print("🐕 Dog is running!")

class Fish(Animal):
    def move(self):
        print("🐟 Fish is swimming!")

class Bird(Animal):
    def move(self):
        print("🐦 Bird is flying!")

# Example Usage
animals = [Dog(), Fish(), Bird()]

for animal in animals:
    animal.move()   # Same method, different behavior!
