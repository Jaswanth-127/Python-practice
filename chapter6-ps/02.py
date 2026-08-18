marks1=int(input("Enter the marks of sub1 :"))
marks2=int(input("Enter the marks of sub2 :"))
marks3=int(input("Enter the marks of sub3 :"))
totalmarks=100
totalperc=(marks1+marks2+marks3)/(300)*(100)

if(marks1>=33 and marks2>=33 and marks3>=33 and totalperc>=40):
    print(" student was passed in 3 subjects",totalperc)
elif(marks1<33 and marks2<33 and marks3<33 and totalperc<40):  
    print(" Student was faild in 3 subjects ",totalperc)  
elif(marks1>=33 and marks2<33 and marks3<33 and totalperc<40):
    print(" Student was faild in 2 subjects ",totalperc)  
elif(marks1>=33 and marks2<33 and marks3<33 and totalperc>40):
    print(" Student was faild in 2 subjects but overall he passed ",totalperc)  
elif(marks1<33 and marks2>=33 and marks3<33 and totalperc<40):  
    print(" Student was faild in 2 subjects ",totalperc)  
elif(marks1<33 and marks2<33 and marks3>=33 and totalperc<40):  
    print(" Student was faild in 2 subjects ","over all he passed  he got",totalperc)  