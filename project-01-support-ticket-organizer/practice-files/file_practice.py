with open("test.txt", "w") as file:
    file.write("First ticket\n")

with open("test.txt", "a") as file:
    file.write("Second ticket\n")
    
with open("test.txt", "a") as file:
    file.write("Third ticket\n")

with open("test.txt", "r") as file:
    contents = file.read()

print("File operations completed successfully!")

print("\nSAVED TICKETS")
print("-------------------------")
print(contents)

