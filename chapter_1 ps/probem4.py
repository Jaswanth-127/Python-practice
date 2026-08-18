# Q)write a python program to print  the content of directory using os module search online  for the function which does that 
import os

# You can change this to any path you want
directory_path = "/"

# Get the contents of the directory
contents = os.listdir(directory_path)

# Print the list of contents
print("Directory contents of", directory_path, ":")
for item in contents:
    print(item)