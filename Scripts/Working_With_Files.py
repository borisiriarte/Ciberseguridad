# 1--Rutas relativas, absolutas y naveegacion con os

import os
import re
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
# --------------------------------------------
# --------------------------------------------
# --------------------------------------------
# --------------------------------------------
# --------------------------------------------
# --------------------------------------------
print("exercise #1".center(50, "-"))

# ruta_actual = os.getcwd()
ruta_actual = Path.cwd()
print(ruta_actual)

subcarpeta = ruta_actual / "practica"

try:
    os.chdir(subcarpeta)
    print(f"Nuevo directorio: {Path.cwd()}")
except FileNotFoundError as e:
    print(f"Error: La carpeta '{subcarpeta.name}' no existe en la ubicación")
except NotADirectoryError:
    print(f"Error: '{subcarpeta.name}' es un archivo, no una carpeta.")

# --------------------------------------------
print("exercise #2".center(50, "-"))

example_path = r"C:\bacon\eggs\spam.txt"
print(os.path.basename(example_path))
print(os.path.dirname(example_path))

# --------------------------------------------
print("exercise #3".center(50, "-"))

ruta_a_ser_tratada = Path(r"D:\Ciberseguridad\Scripts\Eggs\notas.txt")
print(ruta_actual)

if ruta_a_ser_tratada.is_file():
    with open(ruta_a_ser_tratada, "r", encoding="utf-8") as archivo:
        content = archivo.read()
    print(content)
else:
    print("No existe el archivo")

# --------------------------------------------
print("exercise #4".center(50, "-"))

parent_path = os.path.abspath("..")
current_path_1 = os.path.abspath("./datos/entrada.txt")
print(parent_path)
print(current_path_1)

# 1. Ruta absoluta de la carpeta padre (..)
ruta_padre = Path("..").resolve()
print("Ruta absoluta de '..':", ruta_padre)

# 2. Ruta absoluta de './datos/entrada.txt'
ruta_entrada = Path("./datos/entrada.txt").resolve()
print("Ruta absoluta de './datos/entrada.txt':", ruta_entrada)

# --------------------------------------------
print("exercise #5".center(50, "-"))
ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\hello.txt")
with open(ruta, "r", encoding="utf-8") as h:
    content = h.read()
print(content)

# --------------------------------------------
print("exercise #6".center(50, "-"))

ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\sonnet29.txt")
with open(ruta, "r", encoding="utf-8") as archivo:
    content = archivo.readlines()
print(len(content))
stripped_content = [line.strip() for line in content]

print(stripped_content)

# --------------------------------------------
print("exercise #7".center(50, "-"))
ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\saludo.txt")

with open(ruta, "w", encoding="utf-8") as archive:
    content = archive.write("Hola mundo\n")
print("Caracteres escritos:", content)

# --------------------------------------------
print("exercise #8".center(50, "-"))
ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\registro.txt")

with open(ruta, "a", encoding="utf-8") as archive:
    for i in range(3):
        archive.write(f"{i}: This is the line {i}\n")

# --------------------------------------------
print("exercise #9".center(50, "-"))

ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\hello.txt")
before_changes = ""

with open(ruta, "r", encoding="utf-8") as text:
    before_changes += text.read()

#Al utilizar el modo "w" write, este sobreescribre por completo el archivo. borra lo anterior y coloca lo nuevo que se desee colocar

with open(ruta, "w", encoding="utf-8") as nText:
    nText.write("Hello my fellow friends whose lives are so fucke up")

after_changes = ""

with open(ruta, "r", encoding="utf-8") as text:
    after_changes += text.read()

print("Before write method: ", before_changes, "/ After write method: ", after_changes)

# --------------------------------------------
print("exercise #10".center(50, "-"))
ruta = Path(r"D:\Ciberseguridad\Scripts\Eggs\sonnet29.txt")

with open(ruta, "r", encoding="utf-8") as c:
    content = c.readlines()
print(content)

c_lines = 0
c_words = 0
c_chars = 0

for line in content:
    clean_line_list = line.split()
    if clean_line_list:
        c_lines += 1
        c_words += len(clean_line_list)
        for words in clean_line_list:
            c_chars += len(words)


print("El total de lineas es: ", c_lines)
print("El total de palabras es: ", c_words)
print("El total de caracteres es: ", c_chars)

# --------------------------------------------
print("exercise #11".center(50, "-"))

ruta_1 = Path(r"D:\Ciberseguridad\Scripts\Eggs\logs.txt")
ruta_2 = Path(r"D:\Ciberseguridad\Scripts\Eggs\errores.txt")

with open(ruta_1, "r", encoding="utf-8") as content:
    lines = content.readlines()

error_word_regex = re.compile(r"ERROR")

with open(ruta_2, "a", encoding="utf-8") as n_line:
    for line in lines:
        if error_word_regex.search(line):
            n_line.write(line)

# --------------------------------------------
print("exercise #12".center(50, "-"))
ruta_a = Path(r"D:\Ciberseguridad\Scripts\Eggs\borrador.txt")
ruta_b = Path(r"D:\Ciberseguridad\Scripts\Eggs\borrador_enumerado.txt")

with open(ruta_a, "r", encoding="utf-8") as content:
    lines = content.readlines()
counter = 1
with open(ruta_b, "a", encoding="utf-8") as add_line:
    for line in lines:
        add_line.write(f"{counter}: {line}")
        counter += 1

# --------------------------------------------
print("exercise #13".center(50, "-"))

with shelve.open("scores") as db:
    db.clear()
    db["Antonio"] = 120
    db["Boris"] = 100
    db["Angie"] = 150
    db["Diego"] = 230
    db["Eddy"] = 440

with shelve.open("scores") as db:
    print(dict(db))
    for key, value in db.items():
        print(f"{key}: {value}")
# --------------------------------------------
print("exercise #14".center(50, "-"))

with shelve.open("scores") as db:
    db["Boris"] += 200
    db["Angie"] += 300
    db["Roberto"] = 350

    for key, value in db.items():
        print(f"{key}: {value}")
# --------------------------------------------
print("exercise #14".center(50, "-"))

with shelve.open("scores") as db:
    if db.get("Boris"):
        del db["Boris"]
        print("Clave de usuario eliminada")
    else:
        print("la clave no existe")

    print(dict(db))