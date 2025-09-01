# Base Class
class Smartphone:
  def __init__(self, brand, model, storage):
    self.brand = brand
    self.model = model
    self.__storage = storage  # encapsulation

  def phone_info(self):
    return f"{self.brand} {self.model} with {self.__storage}GB storage."

  def get_storage(self):
    return self.__storage

  def set_storage(self, storage):
    if storage > 0:
      self.__storage = storage
    else:
      print("Invalid storage size.")

# Inheritance
class GamingPhone(Smartphone):
  def __init__(self, brand, model, storage, gpu):
    super().__init__(brand, model, storage)
    self.gpu = gpu

  # Polymorphism
  def phone_info(self):
    return f"{self.brand} {self.model} (Gaming) with GPU: {self.gpu}"
        

p1 = Smartphone("Apple", "iPhone 15", 256)
print(p1.phone_info())

g1 = GamingPhone("Asus", "ROG 7", 512, "Adreno 740")
print(g1.phone_info()) 


# Activity 2
class Vehicle:
  def move(self):
    print("This vehicle moves in some way.")

class Car(Vehicle):
  def move(self):
    print("Driving on the road")

class Plane(Vehicle):
  def move(self):
    print("Flying in the sky")

class Boat(Vehicle):
  def move(self):
    print("Sailing on water")

# Testing Polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
  v.move()

