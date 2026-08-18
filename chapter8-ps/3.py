# write a program on recursive program  to calculate sum of first n natural numbers 
def sum(n):
    if(n==0 or n==1):
        return 1
    
    return n + sum(n-1)
num=6
A=sum(num)
print("sum of digits upto ",num,"is :" ,A)
