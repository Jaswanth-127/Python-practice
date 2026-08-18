# # print pattern using functions 
# # ***
# # **
# # *
# def pattern(n):
    
#     for i in range(1,n+1):
#      print((n-1)+"*"*(n))
    
# pattern(3)    
def pattern(n):
    for i in range(n, 0, -1):   # start from n, go down to 1
        print("*" * i)

pattern(3)

     
              