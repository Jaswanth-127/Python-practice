marks=int(input("enter your marks :"))
if(100>=marks>=90):
    print(marks," Grade :Excellent")
elif(90>=marks>=80):
    print(marks,"Grade :A") 
elif(80>=marks>=70):
    print(marks,"Grade :B")       
elif(70>=marks>=60):
    print(marks,"Grade :C")       
elif(60>=marks>=50):
    print(marks,"Grade :D") 
else:
    print( marks,"you are fail Grade :F  ")
