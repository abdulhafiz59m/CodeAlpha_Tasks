import os
import shutil

# Folder containing JPG files
source_folder = "images"

# Folder where JPG files will be moved
destination_folder = "jpg_files"

# Create source folder if it does not exist
if not os.path.exists(source_folder):
    os.mkdir(source_folder)
    print("The 'images' folder was created.")
    print("Please add some .jpg files to it and run the program again.")

else:
    # Create destination folder if it does not exist
    if not os.path.exists(destination_folder):
        os.mkdir(destination_folder)

    # Get all files from the images folder
    files = os.listdir(source_folder)

    moved_files = 0

    for file in files:

        # Check for JPG files
        if file.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)

            print(file, "moved successfully")
            moved_files += 1

    print("\nTotal JPG files moved:", moved_files)