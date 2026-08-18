class Empolyee:
    def __init__(self):
        print("Senbonzakura kageyoshi")
    a= 5

class Programmer(Empolyee):
    def __init__(self):
        super().__init__()
        print("Kurenai")
    b =8

class FF(Programmer):
    def __init__(self):
            super().__init__()
            print("Kurenai kareha")
    c=45

q= Empolyee()
w= Programmer()
e= FF()
