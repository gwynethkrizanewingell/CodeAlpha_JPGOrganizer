import os
import shutil

source_folder = "source_images"
destination_folder = "moved_images"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

moved_count = 0

for file_name in os.listdir(source_folder):

    if file_name.lower().endswith((".jpg", ".jpeg")):

        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)

        shutil.move(source_path, destination_path)

        print(f"Moved: {file_name}")

        moved_count += 1

print(f"\nTotal image files moved: {moved_count}")
print("Task completed successfully!")