with open("www.txt","w") as f:
    f.write(" this file is renamed ")
with open("www.txt","r") as f:
    content = f.read()

with open("www.txt2","w") as f:
    f.write(content)



