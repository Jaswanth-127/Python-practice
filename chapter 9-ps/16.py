def count_word(word):
  with open ("story.txt") as f:
    lines=f.readlines()
    lineno=1
    found=False
    
    
    count=0
    
    for line in lines:
        if(word  in line ):
            print(f"Yes! {word} present in th file at line no {lineno}")
            found=True
            count+=line.count(word)
            
            
        lineno+=1
            
    if (not found):
        print(f"No! {word} is not present in file ")
        
    else:
        print(f"Total no of times the word appear in the file is {count} ")
            
count_word("Python")            
    

