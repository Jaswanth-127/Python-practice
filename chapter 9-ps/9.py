with open("this.txt")as f:
    content=f.read()

with open ("thiscopy.txt","r") as f:
   content_2 = f.read()    

if(content==content_2):
    print("Both files are identical")
else:
    print(" Both Files are not identical")    