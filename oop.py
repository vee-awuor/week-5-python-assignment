class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def fight_crime(self):
        print(f"{self.name} uses {self.power} to fight crime!")

    def reveal_identity(self):
        print(f"{self.name} is from {self.origin}.")

        # Inheritance Tree
class FlyingHero(Superhero):
    def fight_crime(self):
        print(f"{self.name} swoops in from the sky with {self.power}!")

class Speedster(Superhero):
    def fight_crime(self):
        print(f"{self.name} blurs past villains using {self.power}!")

 my_hero = FlyingHero("Vanessa" ,"Creative intelligence" ,"Kenya")
 my_indentity = SecretIndentity("Vanessa" ,"Kenya")
 my_hero.fight_crime()
 my_hero.reveal_identity()