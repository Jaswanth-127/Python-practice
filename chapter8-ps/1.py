# write a program using fucntion to find the greatest of 3 numbers
def greatest_of_3(a,b,c):
    if(a>b and a>c):
        print(a,"is the greater than b and c ")
        return a
    elif(b>a and b>c ):
        print(b,"is the greater than a and c ")
        return b
    else:
        print(c,"is the greter than b and a ")      
        return c
        

    

A=greatest_of_3(12,25.3,52.1)
print("greatest among all is :",A)      
