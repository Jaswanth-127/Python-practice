# # write inches to cms 
def inche_to_centimeters(inches):
    centimeter=inches*(2.54)
    return centimeter
num=39664646464
A=inche_to_centimeters(num)
print(num,"inches in centimeter is : ",A)

# write inches to cms 
def inche_to_centimeters():
    a=int(input("enter the number of inch :"))
    centimeter=a*(2.54)
    return centimeter

A=inche_to_centimeters()
print("inches in centimeter is : ",A)

