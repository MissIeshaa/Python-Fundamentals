# file_organizer.py
# organizes files into folders based on file extension

import os
import shutil


def organize_files(folder):
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        if os.path.isfile(file_path):
            extension = filename.split(".")[-1]
            new_folder = os.path.join(folder, extension)

            if not os.path.exists(new_folder):
                os.makedirs(new_folder)

            shutil.move(file_path, os.path.join(new_folder, filename))


print("Organizing files in current directory...")
organize_files(".")
print("Done!")
