class Class:
    a="checking"
obj=Class()
obj.a=121
print(obj.a)# this prints instances  attribute 
print(Class.a)#this prints class attribute
# so Class attribute is not changed, python prefers the instance attribute over Class attribute 