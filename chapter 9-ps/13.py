def find_word(n):
    with open("notes.txt","r") as f:
        lines=f.readlines()   
        lineno=1
        for line in lines:
            if(n in line):
                print(f"Yes {n} is present  in file at line no{lineno}")
                
            lineno+=1 
            
    if(n  not in line):
          print(f"No {n} is not present in the file")

find_word("F")

# def find_word(n):
#     with open("notes.txt", "r") as f:
#         lines = f.readlines()

#     lineno = 1
#     found = False          # Initially, we assume the word is not found

#     for line in lines:
#         if n in line:
#             print(f"Yes, '{n}' is present at line {lineno}")
#             found = True   # We found the word

#         lineno += 1

#     if not found:
#         print(f"No, '{n}' is not present in the file.")


# find_word("fifa")