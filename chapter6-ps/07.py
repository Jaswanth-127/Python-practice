post = input("Enter : ")
check = input("Enter your words: ")

if(check in post.lower()):
    print("This post contains:", check)
else:
    print("This post does NOT contain:", check)