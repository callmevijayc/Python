try:
    file = open("testFile.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("Finished attempting to read the file.")
    if 'content' in locals():
        print("Content was successfully read.")

    if 'content' not in locals():
        print("Content could not be read due to an error.") 

    if 'file' in locals() and not file.closed:
        file.close()    
