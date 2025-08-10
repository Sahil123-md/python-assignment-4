# Task 1 - Read a File and Handle Errors

try:
    file = open("sample.txt", "r")   # open file in read mode
    for line in file:
        print(line.strip())          # print each line without extra spaces
    file.close()
except FileNotFoundError:
    print("The file 'sample.txt' was not found.")
