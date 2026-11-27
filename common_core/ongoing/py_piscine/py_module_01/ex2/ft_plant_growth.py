class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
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
    rose = Plant("rose", 25.0, 30, 1)
    print("=== Garden Plant Growth ===")
    rose.show()
    n = 0
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.aging()
        rose.grow()
        rose.show()
        n += rose.growth_rate
    print(f"Growth this week: {round(n, 1)}cm")
