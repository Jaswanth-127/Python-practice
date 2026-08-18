class Employee:
    company= "Nvidia"
    def check(self):
        print(f"This employee works at {self.company} for 8 + years ")
class Freelancer:
    internship="TcS"
    def check2(self):
        print(f" I got internship in {self.internship} for 6 months")       
class xyyz(Employee,Freelancer):
    Hi = "I am  A software engineer "     
    def check3(self):
        print(f"{self.Hi} and i have * years + experince  in this field ")   
a = Employee()
b= Freelancer()
c =xyyz()

c.check()
c.check2()
c.check3()