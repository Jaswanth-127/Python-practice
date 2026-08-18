class TwoDvector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    def show(self):
        print(f" the vector  2D is {self.i}i +{self.j}j")

class ThreeDvector(TwoDvector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k
    def show(self):
        print(f" the vector  3D is {self.i}i +{self.j}j +{self.k}k")
a=TwoDvector(2,3)
a.show()
b=ThreeDvector(2,3,4)
b.show()