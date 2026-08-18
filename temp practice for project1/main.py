import random
computer=random.choice([1,2,3])
 

reversedict={1:"Rock",2:"Paper",3:"Scissors"}

Username=input("Enter your Name :")

Game_dict={"q":"Quick game","t" :"Tournament"}

print("\t \t \t \t Select Quick Game  OR Tournament !")



Userchoice_ofgame=input("Enter you Game Mode :") 
Userenter_thegame=Game_dict[Userchoice_ofgame]

print(f"you are registered in  System {Username} and you choose {Userenter_thegame} \n   \t \t \t \t  let's play ! ")

print(" 1= Rock \n 2= Paper \n 3= Scissors")


you=int(input("Enter your choice :"))

print(f"Computer choose {reversedict[computer]} and You choose {reversedict[you]} ")

User_Score=0
Computer_Score=0 

User_Score=User_Score=+1
Computer_Score=Computer_Score=+1

Total_Score=User_Score+Computer_Score

if(Userenter_thegame == "q"):
    while(Total_Score == 3):    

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



 