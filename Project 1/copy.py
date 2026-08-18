import random

computer = random.choice([1, 2, 3])

print("1 = Rock")
print("2 = Paper")
print("3 = Scissors")

you = int(input("Enter your choice: "))

reversedict = {
    1: "Rock",
    2: "Paper",
    3: "Scissors"
}

print(f"You chose {reversedict[you]}")
print(f"Computer chose {reversedict[computer]}")

if computer == you:
    print("It's a draw!")

elif computer == 1 and you == 2:
    print("You win!")

elif computer == 1 and you == 3:
    print("You Lose!")

elif computer == 2 and you == 1:
    print("You Lose!")

elif computer == 2 and you == 3:
    print("You win!")

elif computer == 3 and you == 1:
    print("You win!")

elif computer == 3 and you == 2:
    print("You Lose!")

else:
    print("Invalid input!")