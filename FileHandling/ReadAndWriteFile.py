with open("testFile.txt", "r") as file:
    content = file.read()
    print(content)  


with open("testFile.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        print(line)

with open("testFile.txt", "r") as file:
    for lineTxt in file:
        print(lineTxt.strip()) #strip() is used to remove any leading/trailing whitespace characters, including the newline character.  


with open("testFile.txt", "w") as file: #The "w" mode stands for "write", which allows you to write content to the file. If the file already exists, it will be overwritten. If the file does not exist, it will be created.    
    file.write("Hello, World!")
with open("testFile.txt", "a") as file: #The "a" mode stands for "append", which allows you to add content to the end of the file without overwriting the existing content. 
    file.write("\nThis is an appended line.")   
with open("testFile.txt", "r") as file:
    content = file.read()
    print(content)  


lines_to_write = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("testFile.txt", "a") as file:
    file.writelines(lines_to_write) #The writelines() method is used to write a list of strings to a file. Each string in the list will be written as a separate line in the file.
with open("testFile.txt", "r") as file:
    content = file.read()
    print(content)  