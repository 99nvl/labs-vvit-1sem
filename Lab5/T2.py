class Circle:
    def __init__(self, radius: int) -> None:
        self.radius: int = radius

    def get_radius(self) -> int:
        return self.radius

    def set_radius(self, new_radius: int) -> None:
        self.radius = new_radius

# Пример
circle1 = Circle(52)
print("Радиус:", circle1.get_radius())

circle1.set_radius(67)
print("Новый радиус:", circle1.get_radius())
