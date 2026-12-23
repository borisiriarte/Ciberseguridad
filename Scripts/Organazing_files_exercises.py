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
print("exercise #3".center(50, "-"))

resume_file = Path(os.getcwd()) / "Scripts" / "Orginizing_files" / "sandbox_ch9" / "archives" / "resumen.txt"
print(os.path.abspath(resume_file))
destination_folder = Path(os.getcwd()) / "Scripts" / "Orginizing_files" / "sandbox_ch9" / "reports"
print(destination_folder, "sssssssssssss")
destination_folder.mkdir(exist_ok=True)

shutil.copy(resume_file, destination_folder)
# --------------------------------------------
print("exercise #4".center(50, "-"))
os.chdir(r"Scripts\Orginizing_files")
origin_path = Path(os.getcwd())
# app_log_path = origin_path / "archived/app.log"
# backup_path = origin_path / "backups"

# shutil.copy2(app_log_path, backup_path / "app_backup.log")

# --------------------------------------------
print("exercise #5".center(50, "-"))
archived_path = origin_path / "archived"

for file in archived_path.glob("*.log"):
    if file.name.startswith("processed_"):
        continue

    new_name = archived_path / f"processed_{file.name}"
    shutil.move(file, new_name)
# -------------------------------------------
print("exercise #6".center(50, "-"))
sim_downloads_folder = origin_path / "sim_downloads"
sim_downloads_folder.mkdir(exist_ok=True)

reports_sim_folder = sim_downloads_folder / "reports"
logs_sim_folder = sim_downloads_folder / "logs"
reports_sim_folder.mkdir(exist_ok=True)
logs_sim_folder.mkdir(exist_ok=True)

for entry in sim_downloads_folder.iterdir():
    if not entry.is_file():
        continue

    ext = entry.suffix.lower()
    if ext == ".txt":
        shutil.move(entry, reports_sim_folder/entry.name)
    elif ext == ".log":
        shutil.move(entry, logs_sim_folder/entry.name)
# --------------------------------------------
print("exercise #7".center(50, "-"))
copy_tree_folder = origin_path / "copy_tree"
ct_origin_path = copy_tree_folder / "a_origin"
ct_backup_path = copy_tree_folder / "b_backup"

shutil.copytree(ct_origin_path, ct_backup_path,dirs_exist_ok=True)
# --------------------------------------------
print("exercise #8".center(50, "-"))
# --------------------------------------------
print("exercise #9".center(50, "-"))
# --------------------------------------------
print("exercise #10".center(50, "-"))
# --------------------------------------------
print("exercise #11".center(50, "-"))
# --------------------------------------------
print("exercise #12".center(50, "-"))
# --------------------------------------------
print("exercise #13".center(50, "-"))
# --------------------------------------------
print("exercise #14".center(50, "-"))
