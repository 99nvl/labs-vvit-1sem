class Vehicle:
    def __init__(self, make: str, model: str) -> None:
        self.make: str = make
        self.model: str = model

    def get_info(self) -> str:
        return f"Марка: {self.make}, Модель: {self.model}"

class Car(Vehicle):
    def __init__(self, make: str, model: str, fuel_type: str) -> None:
        super().__init__(make, model)
        self.fuel_type: str = fuel_type

    def get_info(self) -> str:
        base_info = super().get_info()
        return f"{base_info}, Тип топлива: {self.fuel_type}"

# Примр
car_1 = Car("Tesla", "Model 3", "Электро")
print(car_1.get_info())

