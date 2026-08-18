class Animals:
     print("This class represents Animals  ")
class Pets(Animals):
    animals="cats"
    print("This class is child class from Animal as Parent class ")
class Dogs(Pets):
    def bark(self):
        print(f"Dogs will Bark at {self.animals}  ")
        
a =Dogs()
a.bark()
     
     