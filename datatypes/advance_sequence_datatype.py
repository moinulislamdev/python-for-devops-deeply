# import os
# folders = input("Please enter folders name : ").split(" ")
# for folder in folders:

#     try:
#         files = os.listdir(folder)
#     except FileNotFoundError:
#         print("Folder name not found", folder)
#         continue

#     print("==== Listing files the folder of :", folder)
#     for file in files:
#         print(file)



import os


def list_of_files_in_folder(folder):
    try:
        files = os.listdir(folder)
        return files, None

    except FileNotFoundError:
        return None, "Folder not found"

    except NotADirectoryError:
        return None, "This is not a directory"

    except PermissionError:
        return None, "Permission denied"


def main():

    folders = input("Enter folder names: ").split()

    for folder in folders:

        files, error_msg = list_of_files_in_folder(folder)

        if files is not None:

            print(f"\nList of files in folder: {folder}")

            for file in files:
                print(file)

        else:
            print(f"Error in {folder}: {error_msg}")


if __name__ == "__main__":
    main()
