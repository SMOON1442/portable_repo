class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")

    def aging(self) -> None:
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

    def set_height(self, height) -> None:
        if height < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, height can't be negative")
            print("Height update rejected")
            return
        if self._height != 0.0:
            print(f"Height updated: {height}cm")
        self._height = height

    def set_age(self, age) -> None:
        if age < 0:
            print(f"{self.name.capitalize()} ", end="")
            print("Error, age can't be negative")
            print("Age update rejected")
            return
        if self._age != 0:
            print(f"Age updated: {age}days")
        self._age = age


if __name__ == "__main__":
    rose = Plant("rose", 15.0, 10, 1)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose.show()
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-1)
    rose.set_age(-1)
    print("Current state: ", end="")
    rose.show()
