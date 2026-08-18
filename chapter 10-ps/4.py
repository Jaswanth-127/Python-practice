import math
class Calculator:
    def __init__(self,n):
        self.n= n
        
    def square(self):
        print(f"The Square of the number is :{self.n*self.n}")
        
    def cube(self):
        print(f"The cube of the number is :{self.n*self.n*self.n}")
    def square_root(self):
        print(f"The square root of the number is :{math.sqrt(self.n)}")
    def cube_root(self):
        print(f"The cube root of the number is : {self.n**(1/3)}")
    @staticmethod
    def greet(n):
        greetings=input("tell me what is formula for squareroot ?")
        print(f"({greetings}\nthats correct {n} !)")
q=Calculator(128)
q.square()
q.cube()
q.square_root()
q.cube_root()
q.greet("jash")