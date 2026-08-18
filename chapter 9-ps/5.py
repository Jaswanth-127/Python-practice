with open("censored.txt", "r") as f:
    checking = f.read()
    words=["bad","bankai"]

for word in words:
    checking = checking.replace(word, "####")

with open("censored.txt", "w") as f:
    f.write(checking)