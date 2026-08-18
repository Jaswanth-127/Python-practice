class Empolyee:
    a= 5

class Programmer(Empolyee):
    b =8

class FF(Programmer):
    c=45

a =Empolyee()  
print(a.a)
a =Programmer()  
print(a.a , a.b)  
a =FF()    
print(a.a,a.b,a.c)