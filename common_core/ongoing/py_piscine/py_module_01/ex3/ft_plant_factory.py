class Plant:
    def __init__(self, name: str, height: float, age: int, growth_rate: float) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name.capitalize()}: ", end="")
        print(f"{round(self.height, 1)}cm, {self.age} days old")

    def aging(self) -> None:
        self.age += 1
        if self.age in (20, 25, 30, 35):
            self.growth_rate -= 0.2
        if self.growth_rate <= 0:
            self.growth_rate = 0

    def grow(self) -> None:
        self.height += self.growth_rate


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25.0, 30, 0.5)
    print("Created: ", end="")
    rose.show()
    oak = Plant("oak", 200.0, 365, 0.1)
    print("Created: ", end="")
    oak.show()
    cactus = Plant("cactus", 5.0, 90, 1)
    print("Created: ", end="")
    cactus.show()
    sunflower = Plant("sunflower", 80.0, 45, 0.5)
    print("Created: ", end="")
    sunflower.show()
    fern = Plant("fern", 15.0, 120, 1)
    print("Created: ", end="")
    fern.show()
