class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{round(self.get_height(), 1)}cm, {self.get_age()} days old")

    def aging(self) -> None:
        self.grow()
        self._age += 1
        if self._age % 5 == 0:
            self.growth_rate -= 0.2
        if self.growth_rate <= 0:
            self.growth_rate = 0

    def grow(self) -> None:
        self._height += self.growth_rate

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def set_age(self, age) -> None:
        if age < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age
        print(f"Age updated: {age} days")
    
    def set_height(self, height) -> None:
        if height < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {height}cm")

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color
        self.blooming = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.blooming is False:
            print(f"{self.name.capitalize()} has not bloomed yet")
        if self.blooming is True:
            print(f"{self.name.capitalize()} is blooming beautifully!")

    def bloom(self) -> None:
        self.blooming = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.name.capitalize()} now produces a shade of", end="")
        print(f" {self.get_height()}cm long and {self.trunk_diameter}cm wide")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, growth_rate: float,
                 harvest_season:str , nutritional_value: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def aging(self) -> None:
        super().aging()
        self.nutritional_value += 1

if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15.0, 10, 1, "red")
    rose.show()
    print(f"[asking the {rose.name} to bloom]")
    rose.bloom()
    rose.show()
    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 1, 5.0)
    oak.show()
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()
    print("=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, 1, "April", 0)
    tomato.show()
    n = 20
    print(f"[making tomato grow and age for {n} days]")
    for i in range(0, n):
        tomato.aging()
    tomato.show()
