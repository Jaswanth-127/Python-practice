with open("log.txt","r") as f:
          content=f.read()

with open("log.txt",) as f:
        if("python" in content ):
                print("Python is present in the file!")
        else:        
                print("Python is not present in the file!")