f=open("file.txt","r")
data=(f.read())
print(data)
f.close()


f=open("file.txt 2","w")
data=(f.write("Bankai : Hakono Togame"))
print(data)
f.close()