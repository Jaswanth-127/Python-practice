with open("log.txt") as f:
    lines=f.readlines()

    line_no=1
    for line in lines:
        if("python" in line):
            print(f"Python is present in line {line_no}")
            break
        line_no += 1
    else:
        print("python is not present in the file") 
