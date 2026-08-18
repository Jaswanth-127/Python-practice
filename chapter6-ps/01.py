# writea program find greatest of four numbers eneter by user 

a=float(input("enter the value of a  :"))
b=float(input("enter the value of b :"))
c=float(input("enter the value of c :"))
d=float(input("enter the value of d:"))

if(a>b and a>c and  a>d):
    print("a is the greatest among 4")

elif(b>a and  b>c and  b>d):
    print("b is greatest among 4  ") 

elif(c>a and  c>b and c>d):
    print("c is greatest among 4  ")  

elif(d>a and  d>c and  d>b):
    print("d is greatest among 4  ") 

else:
    print("nothing ")