class Employee:
    def __init__(self, first_name, last_name, salary):
        self.__frist_name = first_name
        self.__last_name =last_name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def get_info(self):
        return f"Сотрудник: {self.__frist_name} {self.__last_name}, ЗП: {self.get_salary()}"

    def set_salary(self, new_salary):
        self.__salary = new_salary

class Manager(Employee):
    def __init__(self, first_name, last_name, salary, bonus):
        self.__bonus = bonus
        super().__init__(first_name, last_name, salary)

class Intern(Employee):
    def __init__(self, first_name, last_name, salary, discount_rate):
        super().__init__(first_name, last_name, salary)
        self.__discount_rate = discount_rate

    def get_salary(self):
        base_salary = super().get_salary()
        return base_salary * self.__discount_rate

if __name__ == '__main__':
    employees = Employee("Daria", "Grebennikova", 10000000000)
    manager = Manager("Daria", "Varlamova", 1000000, 20000)
    intern = Intern("Daria", "Daria",40000, 0,5)

    print(employees.get_info())
    print(manager.get_info())
    print(intern.get_info())
