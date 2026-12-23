import os
from pathlib import Path
import shutil


origin = os.getcwd()
print(origin)
of_folder = Path(origin)/ "Orginizing_files"
print(of_folder)

archived_folder = of_folder / "archived/app.log"

# --------------------------------------------
print("exercise #1".center(50, "-"))

path = archived_folder
abs_path = os.path.abspath(path)
print(f"Absolute path: {abs_path}")
if os.path.exists(abs_path):
    print("State: path exists")
    if(os.path.isfile(abs_path)):
        size = os.path.getsize(abs_path)
        print(f"Size: {size} bytes")
    else:
        print("Warning: path is not a folder, it is an archive")
else:
    print("State: archive does NOT exists")

# --------------------------------------------
print("exercise #2".center(50, "-"))

sandbox_ch9 = Path(of_folder) / "sandbox_ch9"
print(sandbox_ch9)
subfolders = ["logs", "reports", "archives"]

for sub in subfolders:
    (sandbox_ch9 / sub).mkdir(parents=True, exist_ok=True)

# --------------------------------------------
print("exercise #2".center(50, "-"))

resume_file = Path(os.getcwd()) / "Scripts" / "Orginizing_files" / "sandbox_ch9" / "archives" / "resumen.txt"
print(os.path.abspath(resume_file))
destination_folder = Path(os.getcwd()) / "Scripts" / "Orginizing_files" / "sandbox_ch9" / "reports"
print(destination_folder, "sssssssssssss")
destination_folder.mkdir(exist_ok=True)

shutil.copy(resume_file, destination_folder)
