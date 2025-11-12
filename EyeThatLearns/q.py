import os
import uuid

# Root directory containing all images (and subfolders)
root_dir = "data"

# Supported image extensions
valid_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp"}

# Loop through all subdirectories
for dirpath, _, filenames in os.walk(root_dir):
    for filename in filenames:
        file_ext = os.path.splitext(filename)[1].lower()
        if file_ext in valid_extensions:
            old_path = os.path.join(dirpath, filename)
            new_name = f"img_{uuid.uuid4().hex}{file_ext}"  # random unique name
            new_path = os.path.join(dirpath, new_name)
            os.rename(old_path, new_path)
            print(f"Renamed: {old_path} → {new_path}")

print("✅ All images renamed with unique random names.")
