class Employee:
    company = "Google"
    def __init__(self,name,salary,exp):
        self.name = name
        self.salary = salary
        self.exp= exp
a = Employee("John", 50000, 5)
print(f"Name is {a.name} \n salary is {a.salary}\n experience is {a.exp}")

class Row(Employee):
    print("Bankai senbonzakura kageyoshi ")

b = Row("Doe",90000,23)
print(f"Name is {b.name} \n salary is {b.salary}\n experience is {b.exp}")
