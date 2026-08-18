with (open("file.txt")) as f:
    content = f.read()
    if("Twinkle " in content):
        print(f"Twinkle is present in the file \n{content}")
    else:
        print("twinkle is not found")    


#   with (open("file.txt")) as f:
    
#     if("Twinkle " in f.read()):
#         print("Twinkle Twinkle little star")
#     else:
#         print("Twinkle is not found")    


