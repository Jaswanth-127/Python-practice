def analyze_log(word):
    with open("server_log.txt", "r") as f:
        lines = f.readlines()

    line_no = 1
    found = False
    count = 0

    for line in lines:
        if word in line:
            print(f"{word} found at line {line_no}")
            found = True
            count += 1

        line_no += 1

    if not found:
        print(f"{word} is not present in the file.")
    else:
        print(f"\nTotal {word} found: {count}")


analyze_log("Low")