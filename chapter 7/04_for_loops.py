
total = 0

# Loop through numbers 1 to 20
for i in range(1, 21):
    # Check if number is even
    if i % 2 == 0:
        total += i

print( "The Sum of Even number between 1 and 20 is :",total)  # Expected output: 110
print( "THE MUTILPILCATION TBALE OF 7 IS :")  # Expected output: 110

for i in range(1,11):
    product=i*7

    print( " 7 ","*",i,"=",product)

fac=1
a=int(input("Enter the number :"))

for i in range(1,a+1):
    fac*=i
    print("THE FACTORIAL OF ",a,"is :",fac)