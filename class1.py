class Pet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age   

    def display(self):
        print (f"Pet {self.name} has been created!") 
        print(f"Pet {self.name} is of specie {self.species} and it's {self.age} years old.")

    def birthday(self):
        print(f"pet {self.name} is celebrating her birthday, hurray!")
    

lady = Pet("Fope", "Human", 24)

lady.display()

lady.birthday()

