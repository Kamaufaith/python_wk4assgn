def modify_content(content):
    # Example modification: convert content to uppercase
    return content.upper()
filename = input("Enter the filename: ")
try:
    with open(filename, 'r') as file:
        content = file.read()
    modified_content = modify_content(content)
    new_filename = "modified_" + filename
    with open(new_filename, 'w') as new_file:
        new_file.write(modified_content)
    print(f"Modified content written to {new_filename}")
except FileNotFoundError:
    print("File not found. Please check the filename and try again.")
except Exception as e:
    print(f"An error occurred: {e}")
