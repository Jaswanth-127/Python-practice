import random
computer=random.choice([1, 2, 3])
userchoice=input("Enter your choice :")
youdict={"rock":1,"paper":2,"scissors":3}
you=youdict[userchoice]


reversedict={1:"rock", 2:"paper", 3:"scissors"}
print(f"you chose {reversedict[you]}\n computer chose {reversedict[computer]} ")


if(computer == you ):
    print("it's a draw!")
elif(computer==1 and you==2):
    print("you win!")
elif(computer==1 and you==3):
    print("you Lose!")
elif(computer==2 and you==1):
    print("you Lose!") 
elif(computer==2 and you==3):
    print("you win!")
elif(computer==3 and you==1):
    print("you win!")
elif(computer==3 and you==2):
    print("you Lose!")        
else:
    print("Invalid input!")
