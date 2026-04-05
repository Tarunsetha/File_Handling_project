from pathlib import Path
import os

# Show all files and folders
def list_items():
    path = Path.cwd()
    items = list(path.rglob('*'))

    print("\n📂 Files & Folders:\n")
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")
    print("-" * 40)


# Create file
def create_file():
    try:
        list_items()
        name = input("Enter file name: ")
        p = Path(name)

        if not p.exists():
            data = input("Enter content: ")
            p.write_text(data)
            print("✅ File created successfully")
        else:
            print("⚠ File already exists")
    except Exception as e:
        print(f"❌ Error: {e}")


# Read file
def read_file():
    try:
        list_items()
        name = input("Enter file name to read: ")
        p = Path(name)

        if p.exists() and p.is_file():
            print("\n📄 File Content:\n")
            print(p.read_text())
            print("\n✅ Read successful")
        else:
            print("⚠ File not found")
    except Exception as e:
        print(f"❌ Error: {e}")


# Update file
def update_file():
    try:
        list_items()
        name = input("Enter file name to update: ")
        p = Path(name)

        if p.exists() and p.is_file():
            print("\n1. Rename file")
            print("2. Overwrite content")
            print("3. Append content")

            choice = int(input("Choose option: "))

            if choice == 1:
                new_name = input("Enter new file name: ")
                p.rename(new_name)
                print("✅ File renamed")

            elif choice == 2:
                data = input("Enter new content: ")
                p.write_text(data)
                print("✅ File overwritten")

            elif choice == 3:
                data = input("Enter content to append: ")
                with open(p, "a") as f:
                    f.write(" " + data)
                print("✅ Content appended")

            else:
                print("⚠ Invalid choice")

        else:
            print("⚠ File not found")

    except Exception as e:
        print(f"❌ Error: {e}")


# Delete file
def delete_file():
    try:
        list_items()
        name = input("Enter file name to delete: ")
        p = Path(name)

        if p.exists() and p.is_file():
            os.remove(p)
            print("✅ File deleted")
        else:
            print("⚠ File not found")
    except Exception as e:
        print(f"❌ Error: {e}")


# Main menu loop
def main():
    while True:
        print("\n===== 📁 File Management System =====")
        print("1. Create File")
        print("2. Read File")
        print("3. Update File")
        print("4. Delete File")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                create_file()
            elif choice == 2:
                read_file()
            elif choice == 3:
                update_file()
            elif choice == 4:
                delete_file()
            elif choice == 5:
                print("👋 Exiting...")
                break
            else:
                print("⚠ Invalid choice")

        except ValueError:
            print("❌ Please enter a valid number")


if __name__ == "__main__":
    main()