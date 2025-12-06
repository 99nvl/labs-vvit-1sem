class Employee:
    def __init__(self, name: str, emp_id: int) -> None:
        self.name: str = name
        self.emp_id: int = emp_id

    def get_info(self):
        return f"Сотрудник {self.name}, id: {self.emp_id}"

class Manager(Employee):
    def __init__(self, name, emp_id, department: str) -> None:
        Employee.__init__(self, name, emp_id)
        self.department: str = department

    def manage_project(self):
        return f"Менеджер {self.name}, управляет проектов в отделе {self.department}"

    def get_info(self):
        return f"Менеджер {self.name}, id: {self.emp_id}, department: {self.department}"

class Technician(Employee):
    def __init__(self, name, emp_id, specialization: str) -> None:
        Employee.__init__(self, name, emp_id)
        self.specialization: str = specialization

    def perform_maintenance(self):
        return f"Техник {self.name} выполняет обслуживание (специализация:{self.specialization})"

    def get_info(self):
        return f"Техник {self.name}, id: {self.emp_id}, специализация: {self.specialization}"

class TechManager(Manager, Technician):
    def __init__(self, name, emp_id, department, specialization) -> None:
        Employee.__init__(self, name, emp_id)
        self.department: str = department
        self.specialization: str = specialization
        self.team = []

    def add_employee(self, employee):
        self.team.append(employee)

    def get_team_info(self):
        if not self.team:
            return f"У {self.name} нет подчиненных"
        text = f"Подчиненные {self.name}:\n"
        for e in self.team:
            text += "-" + e.get_info() + "\n"
        return text

    def get_info(self):
        return (f"TechManager {self.name}, id: {self.emp_id}, отдел: {self.department}, "
                f"специализация: {self.specialization}")


#Проверка
if __name__ == "__main__":
    emp = Employee("Олег", 293449)
    man = Manager("Джордж", 579234, "Реклама")
    tech = Technician("Серый", 143984, "Продажи")
    techman = TechManager("Пеппа", 908123, "ИТ", "DevOps")

    print(emp.get_info())
    print(man.get_info())
    print(tech.get_info())
    print(techman.get_info())
    print()

    print(man.manage_project())
    print(tech.perform_maintenance())
    print(techman.manage_project())
    print(techman.perform_maintenance())
    print()

    techman.add_employee(emp)
    techman.add_employee(man)
    techman.add_employee(tech)

    print(techman.get_team_info())