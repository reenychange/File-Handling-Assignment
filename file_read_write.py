try:
    # Try to open and read the file
    with open('original.txt', 'r') as file:
        content = file.read()

    print("Content of the original file:")
    print(content)

    # Write the modified content to a new file
    with open('modified.txt', 'w') as new_file:
        new_file.write(content.upper())

except FileNotFoundError:
    print("Error: The file you are trying to read does not exist.")

except Exception as e:
    print("An unexpected error occurred:", e)