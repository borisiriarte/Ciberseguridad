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

# 4.- Eliminacion segura y precauciones shutil.rmtree()

# os.unlink(path) elimina un archivo/ riesgo medio(irreversible)
# os.rmdir(path) elimina una carpeta vacia/ riesgo bajo-medio
# shutil.rmtree(path) elimina carpeta, subcarpetas y archivos/ riesgo alto(irreversible)
# send2trash.send2trash(path) envia a la papelera(modulo externo)/ mas seguro para scripts


base_dir = Path(r"D:\Ciberseguridad\Scripts\Orginizing_files")
elimination_folder = base_dir / "elimination"
temp_archive = elimination_folder / "temp_analisis.txt"

if os.path.exists(temp_archive):
    os.unlink(temp_archive)

empty_folder = elimination_folder / "empty_folder"
if os.path.isdir(empty_folder) and not os.listdir(empty_folder):
    os.rmdir(empty_folder)

# Evita borrar si no existe o si coincide con una ruta raíz
test_folder = elimination_folder / "sandbox_borrar"
if os.path.isdir(test_folder):
    shutil.rmtree(test_folder)


# 5.- Comprimir y extraer archivos zipfile
import zipfile
from pathlib import Path

base_dir = Path(r"D:\Ciberseguridad\Scripts\Orginizing_files")
zip_path = base_dir / "zip_files"
aim_path = zip_path / "report_pachage.zip" #Esto lo crea despues

# Crear Zip con compresion deflate
with zipfile.ZipFile(aim_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for archive in Path(zip_path).glob("*.txt"):
        zf.write(archive, arcname=archive.name)

# Leer nombres y extraer de forma segura
destination_extraction = (base_dir / "extracted_reports").resolve()
destination_extraction.mkdir(exist_ok=True)

with zipfile.ZipFile(aim_path, "r") as zf:
    print("Content: ", zf.infolist())
    for info in zf.infolist():
        objective = (destination_extraction / info.filename).resolve()
        if destination_extraction in objective.parents:
            zf.extract(info, path=destination_extraction)

# 6.- Conexión con el proyecto PDF paranoia del capítulo

def search_pdf(root):
    found = []
    for folder, _, archives in os.walk(root):
        for name in archives:
            if name.lower().endswith(".pdf") and not name.endswith("_encrypted.pdf"):
                found.append(os.path.join(folder, name))
    return found

