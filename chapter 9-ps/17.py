def Name_finder(name):
    with open("user.txt") as f:
        lines = f.readlines()

        found = False

        for line in lines:
            if(name in line):
                print(f"Welcome! {name}\n{name} logined Successfully!")
                found = True
                break

        else:
            print(f"{name} is invalid")

Name_finder("Sneha")    