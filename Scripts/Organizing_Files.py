# 9 Orginizing files

# 1.- REcorrer un árbol de carpetas con os.walk()

import os
# base_folder = r"D:\Ciberseguridad\Scripts"

# for current_folder, subfolders, archives in os.walk(base_folder):
#     print(f"Folder: {current_folder}")
#     print(f" Subfolders: {subfolders}")
#     print(f" Archives: {archives}")

#     for archive_name in archives:
#         full_path = os.path.join(current_folder, archive_name)
#         if archive_name.endswith("*.txt"):
#             print(f"  -> Detected text: {full_path}")

# 2.- Copiar archivos y árboles completos(shutil.copy, shutil.copy2, shutil.copytree)

import shutil
from pathlib import Path

origin = Path(r"D:\Ciberseguridad\Scripts\Orginizing_files\evidences\auth.log")
destination_folder = Path(r"D:\Ciberseguridad\Scripts\Orginizing_files\backups")
destination_folder.mkdir(exist_ok=True)

# Copia el archivo dentro de "backups/"
shutil.copy(origin, destination_folder)

# Copia conservando mejor los metadatos (útil para respaldos)
shutil.copy2(origin, destination_folder/"auth_backup.log")

# Copia toda la carpeta 'evidencias' (falla si el destino ya existe, salvo dirs_exist_ok=True)

shutil.copytree(r"D:\Ciberseguridad\Scripts\Orginizing_files\evidences", r"D:\Ciberseguridad\Scripts\Orginizing_files\backups\evidences_copy", dirs_exist_ok=True)

# 3.- Mover y renombrar con shutil.move()

import shutil
from pathlib import Path

base_dir = Path(r"D:\Ciberseguridad\Scripts\Orginizing_files")
logs_folder = base_dir / "incoming_logs"
archived_folder = base_dir / "archived"

# Asegura que la carpeta de destino exista
archived_folder.mkdir(exist_ok=True)

for archive in logs_folder.glob("*.log"):
    # Evita volver a renombrar archivos ya procesados
    if archive.name.startswith("processed_"):
        continue

    new_name = logs_folder / f"processed_{archive.name}"
    shutil.move(archive, new_name)

# Mover un archivo específico a archived
a = logs_folder / "processed_app.log"
b = archived_folder / "app.log"

if a.exists():
    shutil.move(a, b)