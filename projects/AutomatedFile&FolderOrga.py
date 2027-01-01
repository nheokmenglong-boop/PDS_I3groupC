import os
import shutil

EXTENSION_MAP = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Datasets': ['.csv', '.json'],
    'Scripts': ['.py', '.js', '.html'],
}


def organize_folder(target_dir):
  if not os.path.exists(target_dir):
    print(f"Directory '{target_dir}' not found.")
    return

  for filename in os.listdir(target_dir):
    file_path = os.path.join(target_dir, filename)
    if os.path.isdir(file_path):
      continue

    ext = os.path.splitext(filename)[1].lower()
    destination_folder = 'Others'

    for folder, extensions in EXTENSION_MAP.items():
      if ext in extensions:
        destination_folder = folder
        break

    dest_path = os.path.join(target_dir, destination_folder)
    os.makedirs(dest_path, exist_ok=True)

    final_file_path = os.path.join(dest_path, filename)
    if not os.path.exists(final_file_path):
      shutil.move(file_path, final_file_path)
      print(f'Moved: {filename} -> {destination_folder}/')
    else:
      print(f'Skipped (already exists): {filename}')

# Create a safe test folder and dummy files
test_folder = './test_downloads'
os.makedirs(test_folder, exist_ok=True)

for sample in ['photo.jpg', 'notes.pdf', 'data.csv', 'app.py']:
  open(os.path.join(test_folder, sample), 'w').close()

# Run the organizer
organize_folder(test_folder)
# Change './test_downloads' to your target directory path
# organize_folder('./test_downloads')
print('Ready! Uncomment the last line and set your folder path to run.')
