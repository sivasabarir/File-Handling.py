
import os

# -------- Class for File Handling ---------
class FileHandler:
    def create_file(self, filename):
        f = open(filename, "w")
        f.close()
        print("File created.")

    def insert_into_file(self, filename, text):
        f = open(filename, "w")  # overwrite
        f.write(text)
        f.close()
        print("Text inserted (overwritten).")

    def append_to_file(self, filename, text):
        f = open(filename, "a")  # append
        f.write("\n" + text)
        f.close()
        print("Text appended.")

    def replace_in_file(self, filename, old_text, new_text):
        f = open(filename, "r")
        content = f.read()
        f.close()
        content = content.replace(old_text, new_text)
        f = open(filename, "w")
        f.write(content)
        f.close()
        print("Text replaced.")

    def read_file(self, filename):
        f = open(filename, "r")
        print("\n--- File Content ---")
        print(f.read())
        print("---------------------")
        f.close()

    def rename_file(self, old_name, new_name):
        os.rename(old_name, new_name)
        print("File renamed.")

    def delete_file(self, filename):
        os.remove(filename)
        print("File deleted.")

    def get_current_directory(self):
        print("Current Directory:", os.getcwd())

    def change_directory(self, path):
        os.chdir(path)
        print("Directory changed to:", os.getcwd())


# -------- Menu Driven Program ---------
def main():
    handler = FileHandler()  # Create object of FileHandler

    while True:
        print("\n===== FILE MENU =====")
        print("1. Create File")
        print("2. Insert (Overwrite)")
        print("3. Append")
        print("4. Replace Text")
        print("5. Read File")
        print("6. Rename File")
        print("7. Delete File")
        print("8. Get Current Directory")
        print("9. Change Directory")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter file name: ")
            handler.create_file(name)

        elif choice == "2":
            name = input("Enter file name: ")
            text = input("Enter text: ")
            handler.insert_into_file(name, text)

        elif choice == "3":
            name = input("Enter file name: ")
            text = input("Enter text: ")
            handler.append_to_file(name, text)

        elif choice == "4":
            name = input("Enter file name: ")
            old = input("Old text: ")
            new = input("New text: ")
            handler.replace_in_file(name, old, new)

        elif choice == "5":
            name = input("Enter file name: ")
            handler.read_file(name)

        elif choice == "6":
            old = input("Enter old file name: ")
            new = input("Enter new file name: ")
            handler.rename_file(old, new)

        elif choice == "7":
            name = input("Enter file name: ")
            handler.delete_file(name)

        elif choice == "8":
            handler.get_current_directory()

        elif choice == "9":
            path = input("Enter new path: ")
            handler.change_directory(path)

        elif choice == "0":
            print("Exited Successfully!")
            break

        else:
            print("Invalid choice!")


# Run program
if __name__ == "__main__":
    main()
