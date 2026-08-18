with open("donkey.txt","r") as f:
  checking= f.read()


with open("donkey.txt","w") as f:
  
       f.write(checking.replace("##00", "Donkey"))