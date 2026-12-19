# 1--Rutas relativas, absolutas y naveegacion con os

import os
# Ver y cambiar el directorio de trabajo actual
current_path = os.getcwd()
print(current_path)
# os.chdir(r"C:\Ciberseguridad\Scripts\Eggs")

#Separar directorio (dir name) y archivo (base name)
path = r"C:\Bacon\Eggs\spam.txt"
dir_name = os.path.dirname(path)
base_name = os.path.basename(path)

print(dir_name, base_name)

# Resolver una ruta relativa usando '.' (actual) o '..' (padre)
parent_path = os.path.abspath("..")
current_path_1 = os.path.abspath("."
".")
print(parent_path)

# 2-- Lectura de archivos de texto: read() vs readlines()

#Leer todo el contenido como un solo string

with open("d:\\Ciberseguridad\\Scripts\\Eggs\\spam.txt", "r", encoding="utf-8") as archivo:
    full_content = archivo.read()

print(full_content)

with open("d:\\Ciberseguridad\\Scripts\\Eggs\\spam.txt", "r", encoding="utf-8") as archivo:
    full_content = archivo.readlines()

print(full_content)

# 3-- Escritura ("w") y anexado ("a")


with open(r"D:\Ciberseguridad\Scripts\Eggs\registro.txt", "w", encoding="utf-8") as f:
        f.write("Inicio del registro\n")

with open(r"D:\Ciberseguridad\Scripts\Eggs\registro.txt", "a", encoding="utf-8") as f:
        f.write("Nueva entrada\n")

with open(r"D:\Ciberseguridad\Scripts\Eggs\new.txt", "w", encoding="utf-8") as f:
        f.write("Inicio del registro\n")

# 4-- Archivos binarios y percistencia shelve
# Archivos binarios

from pathlib import Path

bin_path = Path(r"d:\Ciberseguridad\Scripts\Eggs\datos.bin")
bin_path.parent.mkdir(parents=True, exist_ok=True)

#Escribir Bytes (nota el prefijo b"" antes de las comillas)
with open(bin_path, "wb") as archivo:
    archivo.write(b"\x48\x6f\x6c\x61")

#Leer bytes
with open(bin_path, "rb") as archivo:
    bytes_content = archivo.read()
    print("raw: ", bytes_content)
    print("En hex: ", bytes_content.hex())

#Persistencia con shelve
import shelve
db_path = r"d:\Ciberseguridad\Scripts\Eggs\mi_boveda"

#Paso A: Guardar datos por primera vez
with shelve.open(db_path) as db:
    db["objectives"] = ["192.168.1.1", "10.0.0.5"]
    db["puertos_abiertos"] = {22: "SSH", 80: "HTTP"}
    db["intentos"] = 3

#Paso B: Leer y modificar datos despues (en otro script o ejecucion)

with shelve.open(db_path) as db:
    #Leer igual que un diccionario
    print("saved objectives: ", db.get("objectives"))
    print("Avaliable keys: ", list(db.keys()))
    #Actualizar un valor simple
    db["intentos"] += 1


#5--- Guardar código o estructuras legibles con pprint.pformat()

import pprint
config = {'host': 'localhost', 'puerto': 8080, 'modulos': ['auth', 'logs']}
formatted_text = "config" + pprint.pformat(config) + "\n"

with open(r"d:\Ciberseguridad\Scripts\Eggs\config_generada.py", "w", encoding="utf-8") as f:
    f.write(formatted_text)




