with open("notes.txt","w") as f:
    f.write("Hero is great \nhe was cool and he was a good person\nHero is courage and completes his duty with honesty\n")
def find_word(n):
    with open("notes.txt","r") as f:
        lines=f.readlines()   
        lineno=1
        for line in lines:
            if(n in lines): 
                print(f"Yes {n} is present  in file at line no{lineno}")
                break
            lineno+=1 
        else:
            print(f"No {n} is not present in the file ")


find_word("Heros")