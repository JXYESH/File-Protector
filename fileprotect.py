import base64

print("File Protection Utility")
print("1. Protect File")
print("2. Restore File")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    filename = input("Enter file name: ")

    with open(filename, "rb") as file:
        data = file.read()

    encoded_data = base64.b64encode(data)

    protected_file = filename + ".protected"

    with open(protected_file, "wb") as file:
        file.write(encoded_data)

    print("File protected successfully!")
    print("Saved as:", protected_file)

elif choice == "2":
    filename = input("Enter protected file name: ")

    with open(filename, "rb") as file:
        data = file.read()

    decoded_data = base64.b64decode(data)

    restored_file = "restored_" + filename.replace(".protected", "")

    with open(restored_file, "wb") as file:
        file.write(decoded_data)

    print("File restored successfully!")
    print("Saved as:", restored_file)

else:
    print("Invalid choice!")