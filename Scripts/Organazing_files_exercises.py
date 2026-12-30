import os
from pathlib import Path
import shutil
import zipfile
from datetime import datetime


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

if ct_origin_path.exists():
    shutil.copytree(ct_origin_path, ct_backup_path,dirs_exist_ok=True)
    print(f"Updated backup on: {ct_backup_path}")
else:
    print("b_backup folder does not exists.")
# --------------------------------------------
print("exercise #8".center(50, "-"))
def dry_run(o_folder, r_folder, prefix, d_r):
    DRY_RUN = d_r #Cambia a False cuando quieras ejecutar la copia real

    base_folder = o_folder
    receiving_folder = r_folder

    if not base_folder.exists():
        print("La carpeta de evidencias no existe")
    elif DRY_RUN:
        print(f"[DRY_RUN] Clonando árbol: {base_folder} -> {receiving_folder}")
        for item in base_folder.rglob("*"):
            relative_destinantion = item.relative_to(base_folder)
            final_path = receiving_folder / relative_destinantion
            if item.is_file():
                state = "SOBRESCRIBIR" if final_path.exists() else "COPIAR"
                print(f"[{state}] {item.name} -> {final_path}")
    else:
        shutil.copytree(base_folder, receiving_folder, dirs_exist_ok=True)
        print(f"Respaldo completado en: {receiving_folder}")

# --------------------------------------------
print("exercise #9".center(50, "-"))
exercise_9_path = origin_path / "exercise_9"
exercise_9_path.mkdir(exist_ok=True)

try:
    from send2trash import send2trash
except ImportError:
    send2trash = None

temp_file = exercise_9_path / "temp_file.txt"
if temp_file.exists():
    if send2trash is not None:
        send2trash(temp_file)
        print(f"File send to trash: ", {temp_file.name})
    else:
        print("Warning: 'send2trash' is not installed. File was not deleted for security reasons")
# --------------------------------------------
print("exercise #10".center(50, "-"))
exercise_10_path = origin_path / "exercise_10"
exercise_10_path.mkdir(exist_ok=True)

items = os.listdir(exercise_10_path)
print(items)

if exercise_10_path.exists():
    for item_name in items:
        folder_path = exercise_10_path / item_name
        try:
            folder_path.rmdir()
            print(f"Deleted folder: {item_name}")
        except OSError:
            pass

# --------------------------------------------
print("exercise #11".center(50, "-"))
exercise_11_path = origin_path / "exercise_11"

items = os.listdir(exercise_11_path)
inventory_path = {}

for dirpath, dirnames, filenames in os.walk(exercise_11_path):
    current_path = Path(dirpath)
    level = len(current_path.relative_to(exercise_11_path).parts)

    inventory_path.setdefault(level, {"folders": 0, "files": 0})
    inventory_path[level]["folders"] += len(dirnames)
    inventory_path[level]["files"] += len(filenames)

for level in sorted(inventory_path):
    data = inventory_path[level]
    print(f"Level {level}: {data['folders']} folders, {data['files']} files")

print(inventory_path)
# --------------------------------------------
print("exercise #12".center(50, "-"))
exercise_12_path = origin_path / "exercise_12"
ignored_folders = {".git", "_pychache_"}

for dirpath, dirnames, filenames in os.walk(exercise_12_path):
    current_path = Path(dirpath)

    #Verify if .git or _pycache_ are in any part in the current path
    if any(part.lower() in ignored_folders for part in current_path.parts):
        continue

    for file in filenames:
        if file.lower().endswith((".bak", ".pdf")):
            print(current_path / file)

def buscar_archivos(ruta_raiz, extensiones=(".pdf", ".bak"), carpetas_ignoradas={"__pycache__", ".git"}):
    raiz = Path(ruta_raiz).resolve()
    encontrados = []

    for dirpath, dirnames, filenames in os.walk(raiz):
        # Podamos dirnames in-place para que os.walk() ni siquiera entre en ellas
        dirnames[:] = [d for d in dirnames if d not in carpetas_ignoradas]

        for archivo in filenames:
            if archivo.lower().endswith(extensiones):
                ruta_completa = Path(dirpath) / archivo
                encontrados.append(ruta_completa)
                print(ruta_completa)

    return encontrados

# Ejemplo de uso
resultados = buscar_archivos("exercise_12")
print(f"\nTotal encontrados: {len(resultados)}")
# --------------------------------------------
print("exercise #13".center(50, "-"))
exercise_13_path = origin_path / "exercise_13"
zip_path = exercise_13_path / "backup.zip"

ignored_folders = {".git", "_pychache_"}

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for dirpath, dirnames, filenames in os.walk(exercise_13_path):
        current_path = Path(dirpath)
        relative_path = current_path.relative_to(exercise_13_path)

        #Verify if .git or _pycache_ are in any part in the current path
        if any(part.lower() in ignored_folders for part in current_path.parts):
            continue
        for file in filenames:
            if file.lower().endswith((".txt", ".pdf", ".py")):
                zf.write(current_path / file, arcname=relative_path / file)
# --------------------------------------------
print("exercise #14".center(50, "-"))
exercise_14_path = origin_path / "exercise_14"
zip_path = exercise_14_path / "excluded.zip"

ignored_files = (".txt", ".py")

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for dirpath, dirnames, filenames in os.walk(exercise_14_path):
        current_path = Path(dirpath)
        relative_path = current_path.relative_to(exercise_14_path)

        for file in filenames:
            if not file.lower().endswith(ignored_files):
                zf.write(current_path/file, arcname=relative_path/file)

# --------------------------------------------
print("exercise #15".center(50, "-"))
exercise_15_path = origin_path / "exercise_15"
folder_extraction_path = (exercise_15_path).resolve()
folder_extraction_path.mkdir(exist_ok=True)
zip_to_extract_path = exercise_15_path / "backup.zip"

with zipfile.ZipFile(zip_to_extract_path, "r") as zf:
    for info in zf.infolist():
        objective = (folder_extraction_path / info.filename).resolve()
        if folder_extraction_path in objective.parents:
            zf.extract(info, path=folder_extraction_path)

# --------------------------------------------
print("exercise #16".center(50, "-"))
exercise_16_path = (origin_path / "exercise_12").resolve()
exercise_16_path.mkdir(exist_ok=True)

umbral = 100 * 1024 * 1024 

for dirpath, dirnames, filenames in os.walk(exercise_16_path):
    current_path = Path(dirpath)
    for file in filenames:
        file_path = current_path / file
        size = os.path.getsize(current_path / file)

        if size > umbral:
            print(f"{file_path} -> {size} bytes")

# --------------------------------------------
print("exercise #17".center(50, "-"))
exercise_17_path = (origin_path / "exercise_11").resolve()
base = exercise_17_path

parent_path = Path()
tamaños = {}
conteos = {}

for dirpath, dirnames, filenames in os.walk(base):
    current_path = Path(dirpath).resolve()

    if current_path == base:
        continue

    relation_dir = current_path.relative_to(base).parts
    carpeta_raiz = f"folder {relation_dir[0]}"


    tamaños.setdefault(f"folder {relation_dir[0]}", 0)
    conteos.setdefault(f"folder {relation_dir[0]}", 0)


    tamaños[f"folder {relation_dir[0]}"] += sum(os.path.getsize((current_path / file)) for file in filenames )
    conteos[f"folder {relation_dir[0]}"] += len(filenames)

if tamaños:
    key_t, val_t = max(tamaños.items(), key = lambda x:x[1])
    key_c, val_c = max(conteos.items(), key = lambda x:x[1])

    print(f"La carpeta con mas archivos fue: {key_c}: {val_c}")
    print(f"La carpeta con el mayor peso fue: {key_t}: {val_t}")
else:
    print("No se encontraron subcarpetas")

# --------------------------------------------
print("exercise #18".center(50, "-"))
root_path = Path(origin_path / "exercise_17").resolve()
zip_path = Path(origin_path / "exercise_18").resolve()
root_path.mkdir(exist_ok=True)
zip_path.mkdir(exist_ok=True)

archivos_zip = [item for item in zip_path.iterdir() if item.is_file() and item.name.lower().endswith(".zip")]

if not archivos_zip:
    shutil.make_archive(f"{zip_path / "carpeta_1"}", "zip", root_dir=root_path)
else:
    file_name= Path(archivos_zip[-1].name)
    new_number = int(file_name.stem[-1]) + 1

    new_name_file = file_name.stem[:-1] + f"{new_number}"

    shutil.make_archive(f"{zip_path / f"{new_name_file}"}", "zip", root_dir=root_path)

# if total_archivos_zip == 0:
#     shutil.make_archive()

# --------------------------------------------
print("exercise #19".center(50, "-"))
root_path = Path(origin_path / "exercise_19").resolve()

def fill_gap_file(ext: str, files_path: Path):
    files_path.mkdir(exist_ok=True)

    ranges = []
    file_name = ""
    for _,_, filenames in os.walk(files_path):
        for file in filenames:
            if file.lower().endswith(ext):
                base, extension = os.path.splitext(file)
                for i in range(len(base)):
                    if base[i].isdigit():
                        number = int(base[i:])
                        num_len = len(base[i:])
                        file_name = base[:i]
                        ranges.append(number)
                        break

    for i in range(ranges[0] + 1, ranges[-1]):
        nStr = str(i)

        new_file_name = file_name + f"{i:0{num_len}d}" + ext
        file_path = files_path / new_file_name

        print(file_path)

        with open(file_path, "a", encoding="utf-8") as f:
            pass

    return

fill_gap_file(".txt", root_path)

def fill_gap_file_1(ext: str, folder_path: Path):
    folder_path.mkdir(exist_ok=True)
    archivos_encontrados = []

    # 1. Recolectar los archivos en la carpeta principal (sin subcarpetas)
    for file_path in folder_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() == ext.lower():
            base = file_path.stem
            for i in range(len(base)):
                if base[i].isdigit():
                    prefix = base[:i]
                    num_str = base[i:]
                    # Guardamos: (valor_numerico, largo_ceros, prefijo, ruta_actual)
                    archivos_encontrados.append((int(num_str), len(num_str), prefix, file_path))
                    break

    # 2. Ordenar por el número real (1, 3, 5...) para evitar desórdenes
    archivos_encontrados.sort(key=lambda item: item[0])

    if not archivos_encontrados:
        print("No se encontraron archivos numerados.")
        return

    # 3. Recorrer la secuencia esperada empezando desde el primer número (ej. 1)
    esperado = archivos_encontrados[0][0]

    for num_actual, ancho_ceros, prefix, ruta_actual in archivos_encontrados:
        if num_actual != esperado:
            nuevo_nombre = f"{prefix}{esperado:0{ancho_ceros}d}{ruta_actual.suffix}"
            nueva_ruta = folder_path / nuevo_nombre

            print(f"Renombrando: {ruta_actual.name} -> {nuevo_nombre}")
            ruta_actual.rename(nueva_ruta)

        esperado += 1

# --------------------------------------------
print("exercise #20".center(50, "-"))

root_path = Path(origin_path / "exercise_20").resolve()
destination_path = Path(root_path / "processed").resolve()
root_path.mkdir(exist_ok=True)
destination_path.mkdir(exist_ok=True)


marca = marca = b"[ENCRYPTED]"

created = []
state = "Success"
procesados = 0
executed_rollback = False

try:

    for dirpath, dirnames, filenames in os.walk(root_path):
        current_path = Path(dirpath).resolve()

        for file in filenames:
            lowFile = file.lower()
            if lowFile.endswith(".pdf"):
                if lowFile.startswith("enc_") or lowFile.endswith("_encrypted.pdf"):
                    continue
                base, ext = os.path.splitext(lowFile)
                enc_file = base + "_encrypted" + ext

                with open(current_path / file, "rb") as rf:
                    original_data = rf.read()

                if (destination_path / enc_file).exists():
                    raise FileExistsError(f"Ya existe:  {destination_path /enc_file}")

                with open(destination_path / enc_file, "wb") as wf :
                    wf.write(marca + original_data)

                created.append(destination_path/enc_file)

                procesados += 1
except Exception as error:
    state = "Faliure"
    detalle_error = f"{type(error).__name__}: {error}"
    print(f"Error detectado: {error}. Iniciando rollback...")
    for file in created:
        file.unlink(missing_ok=True)

    executed_rollback = True
finally:
    # Este bloque SIEMPRE se ejecuta, haya error o no
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record_path = root_path / "record" / "resumen_pipeline.txt"


    lineas_resumen = [
        f"=== EJECUCIÓN PIPELINE ({fecha_hora}) ===",
        f"Estado final: {state}",
        f"Archivos procesados con éxito: {procesados}",
        f"Rollback ejecutado: {'Sí' if executed_rollback else 'No'}",
        f"Detalle de error: {detalle_error}",
        "-" * 45 + "\n"
    ]

    with open(record_path, "a", encoding="utf-8") as log_file:
        log_file.write("\n".join(lineas_resumen))


