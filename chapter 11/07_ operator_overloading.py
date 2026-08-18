class checking:
    def __init__(self,value):
        self.value=value

    def __truediv__(self,other):
        return self.value/other.value
a =checking(15)
b= checking(5)
print(a/b)
    