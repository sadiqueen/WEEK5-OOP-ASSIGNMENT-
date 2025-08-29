class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage   # private attribute (encapsulation)

    def get_storage(self):
        return self.__storage

    def set_storage(self, new_storage):
        if new_storage > 0:
            self.__storage = new_storage
        else:
            print("Storage must be positive!")

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}")

    def info(self):
        return f"{self.brand} {self.model} with {self.__storage}GB storage"


# Inheritance Example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game_name):
        print(f"{self.brand} {self.model} is playing {game_name} with {self.gpu} GPU!")


# Using the classes
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")

print(phone1.info())
phone1.call("123-456-7890")

print(phone2.info())
phone2.play_game("Genshin Impact")
