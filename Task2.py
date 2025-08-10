# Task 2 - Write and Append Data to a File

# write data to file
data = input("Enter some data: ")
file = open("output.txt", "w")   # write mode
file.write(data + "\n")
file.close()

# append data to file
more_data = input("Enter more data to append: ")
file = open("output.txt", "a")   # append mode
file.write(more_data + "\n")
file.close()

# read and display final content
file = open("output.txt", "r")
print("Final file content:")
for line in file:
    print(line.strip())
file.close()
