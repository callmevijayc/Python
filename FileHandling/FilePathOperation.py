import os
# Get the current working directory
current_directory = os.getcwd()
print(f"Current Directory: {current_directory}")

os.rmdir("new_folder1")
print("New folder removed.")

os.mkdir("new_folder1")
print("New folder created.")  
os.chdir("new_folder1")  
current_directory = os.getcwd()
print(f"Current Directory after creating new folder: {current_directory}")


dir_path = "new_folder1"
if os.path.exists(dir_path):
    print(f"The directory '{dir_path}' exists.")
else:
    print(f"The directory '{dir_path}' does not exist.")    
 
file_name = "test_file.txt"
if os.path.isfile(file_name):
    print(f"The file '{file_name}' exists.")
else:
    print(f"The file '{file_name}' does not exist.")

full_path = os.path.join(current_directory, "test_file.txt")
print(f"Full path to the file: {full_path}")    