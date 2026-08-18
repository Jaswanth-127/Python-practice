def greets(name, ending="HADO #99"):
    print("Good day", name)
    print(ending)
    return "yare yare"

# Call with both arguments
a = greets("Aizen", "siyonara")
print(a)

# Call with only one argument (ending will use default)
b = greets("Ichigo")
print(b)
