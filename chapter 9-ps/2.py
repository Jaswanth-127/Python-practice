import random
def game():
    score = random.randint(1, 500)
    
    with open("hi_score.txt","r") as f:
        hi_score = f.read()
    if(hi_score != ""):
        hi_score=int(hi_score)
    else:
        hi_score=0

    print(f"Your score is  :{score} ")
    if(score>hi_score):
        with open("hi_score.txt","w") as f:
            f.write(str(score))   
            return score
      
game()
      