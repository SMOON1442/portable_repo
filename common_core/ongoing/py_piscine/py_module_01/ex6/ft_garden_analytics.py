class Plant:
    def __init__(self, name: str, height: float,
                 age: int, growth_rate: float) -> None:
        self.name = name
        self._height = 0.0
        self._current_age = 0
        self.set_height(height)
        self.set_current_age(age)
        self.growth_rate = growth_rate
        self.stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self.__grow_count = 0
            self.__age_count = 0
            self.__show_count = 0

        def get_grow_count(self) -> int:
            return self.__grow_count

        def set_grow_count(self, value: int) -> None:
            self.__grow_count = value

        def get_age_count(self) -> int:
            return self.__age_count

        def set_age_count(self, value: int) -> None:
            self.__age_count = value

        def get_show_count(self) -> int:
            return self.__show_count

        def set_show_count(self, value: int) -> None:
            self.__show_count = value

    @staticmethod
    def check_year_old(age) -> bool:
        print(f"Is {age} days more than a year? -> {age > 365}")
        return age > 365

    @classmethod
    def construct(cls):
        return cls("Unknown plant", 0.0, 0, 0)

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{round(self.get_height(), 1)}cm, {self.get_current_age()} days old")
        self.stats.set_show_count(self.stats.get_show_count() + 1)

    def age(self, days) -> None:
        self.grow(days)
        self.set_current_age(self.get_current_age() + days)
        if self.get_current_age() % 5 == 0:
            self.growth_rate -= 0.2
        if self.growth_rate <= 0:
            self.growth_rate = 0
        self.stats.set_age_count(self.stats.get_age_count() + 1)

    def grow(self, amount) -> None:
        self.set_height(self.get_height() + (self.growth_rate * amount))
        self.stats.set_grow_count(self.stats.get_grow_count() + 1)

    def get_current_age(self) -> int:
        return self._current_age

    def set_current_age(self, age) -> None:
        if age < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, age can't be negative")
            print("Age update rejected")
            return
        self._current_age = age
        print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self._height

    def set_height(self, height) -> None:
        if height < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {height}cm")

    def show_stats(self):
        print(f"[statistics for {self.name.capitalize()}]")
        print(f"Stats: \n{self.stats.get_grow_count()} " 
        f"grow {self.stats.get_age_count()} age "
        f"{self.stats.get_show_count()} show")
        self.stats.set_grow_count(self.stats.get_grow_count() + 1)


class Flower(Plant):
    def __init__(self, name, height, age, growth_rate, color) -> None:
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
    def __init__(self, name, growth_rate, height, age, trunk_diameter) -> None:
        super().__init__(name, growth_rate, height, age)
        self.trunk_diameter = trunk_diameter

    class Stats(Plant.Stats):
        def __init__(self):
            super().__init__()
            self.__produce_shade_count = 0

        def get_produce_shade_count(self) -> int:
            return self.__produce_shade_count

        def set_produce_shade_count(self, value) -> None:
            self.__produce_shade_count = value

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.name.capitalize()} now produces a shade of", end="")
        print(f" {self.get_height()}cm long and {self.trunk_diameter}cm wide")
        self.stats.set_produce_shade_count(self.stats.get_produce_shade_count() + 1)

    def show_stats(self):
        super().show_stats()
        print(f"{self.stats.get_produce_shade_count()} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, harvest_season: str,
                 nutritional_value: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1


class Seed(Flower):
    def __init__(self, name: str, height: float, current_age: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, current_age, growth_rate, color)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds += round(self.growth_rate * (self.get_current_age() / 2))

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


def plant_stats(plant: Plant) -> None:
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.check_year_old(30)
    Plant.check_year_old(400)
    print("\n=== Flower")
    rose = Flower("rose", 15.0, 10, 5, "red")
    rose.show()
    rose.show_stats()
    rose.grow(1)
    rose.bloom()
    rose.show()
    rose.show_stats()
    print("\n=== Tree")
    tree = Tree("oak", 200.0, 365, 0.5, 5.0)
    tree.show()
    tree.show_stats()
    print("[asking tree to produce shade]")
    tree.produce_shade()
    tree.show_stats()
    print("\n=== Seed")
    sunflower = Seed("sunflower", 80.0, 45, 2, "yellow")
    sunflower.show()
    sunflower.show_stats()
    sunflower.bloom()
    sunflower.age(20)
    sunflower.show()
    sunflower.show_stats()
    print("\n=== Anonymous")
    anon = Plant.construct()
    anon.show()
    plant_stats(anon)
