# class Programmer:
#     # name=input("Enter the name: ")
#     name="John "
#     exp=8
#     salary=541000
#     language="python "

# emp=Programmer()
# print(emp.name,emp.exp,emp.salary,emp.language)

class Programmer:
    company="microsoft"
    def __init__(self,name,exp,salary,lang):
        self.name=name
        self.exp=exp
        self.salary=salary
        self.lang=lang
        print("This person is working in microsft and these are his  details ")
emp=Programmer("John",8,3400000,"Python")
print(f" Name : {emp.name}\n Exp  : {emp.exp}years+\n Salary: {emp.salary}\n Language : {emp.lang}\n working in : {emp.company}")
        



