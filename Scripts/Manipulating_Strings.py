#Avoid escapes by alterning quotes or using multiline strings
secure_message = "It is not necessary to escape the apostrophe in O'Reilly. "

alert_template = """Security message:
\t- Access attempt detected
\t- Rout: C:\\Users\\Admin\\logs"""

#Raw string: ideal for routs or regular expressions without double slashes

raw_route = r"C:\Users\Admin\Documents\report.txt"

print(secure_message)
print(alert_template)
print(raw_route)

ticket_code = "INC-2026-0842"

prefix = ticket_code[0:3]
year = ticket_code[4:8]
foliant = ticket_code[-4:]

#To "change" an slice, it is necessary to build a new string
updated_code = "SRV" + ticket_code[3:]

print("inc" in ticket_code.lower())
print(updated_code)

#3.- Text cleaning, validation, and Formatting
plain_text = "   ana.garcia@empresa.com \n"
formatted_entry = plain_text.strip().lower()

print(formatted_entry)
print(formatted_entry.endswith(".com"), "endswith()")
print("1234".isdecimal(), "isdecimal()")
print("Monthly Report".istitle(), "istitle()")

#alignment in the console
print("STATE".ljust(12, ".") + "OK".rjust(6, "-"))
print("PANEL".center(18, "*"))

#4.- split() and join() (comic strip project style)
csv_ports = "22, 80, 433, 8080"
ports = [p.strip() for p in csv_ports.split(",")]

list_md = "\n".join(f"- Port: `{p}`" for p in ports)

print([p for p in ports], ".................")

print(list_md)

#5.- Modern updates: f-strings, removeprefix() and removvesuffix()
archive = "backup_2026_12_07.tar.gz"

#Remove exact prefix and suffix (safer than strip())
without_prefix = archive.removeprefix("backup_")
clean_name = without_prefix.removesuffix(".tar.gz")

context = "production"
outline = f"Archive: {clean_name} | context: {context.upper()}"

print(outline)

#6.- Automation with Pyperclip (clean up and format what you copied)
# import pyperclip

# def normalize_clipboard():
#     text = pyperclip.paste()
#     lines = [line.strip() for line in text.splitlines() if line.strip()]
#     result = "\n".join(f"* {line}" for line in lines)
#     pyperclip.copy(result)
#     return result

# texto_ejemplo = """
#     Listas de animales

#     Listas de vida acuática
#         Listas de cultivares
# """

# pyperclip.copy(texto_ejemplo)

# output = normalize_clipboard()
# print("Copied result in clipboard:\n", output, "------------------------")


print("exercises".center(50, "*"))
print("Exercise #1".center(50, "-"))

def replace_word(text, target, replace_for):
    if not target:
        return text

    word_list = " ".join([(replace_for + word[len(target):]) if target in word else word for word in text.split(" ")])

    return word_list

def better_replace_word(text, target, replace_for):
    if not target:
        return text
    return replace_for.join(text.split(target))

print(replace_word("white cat, black cat", "cat", "dog"))
print(better_replace_word("white cat, black cat", "cat", "hello"))

print("world" in "hello world")
print("gato, azul -gato".split("gato"))
print("perro".join("gato, azul -gato".split("gato")))

print("world"[5:])

print("Exercise #2".center(50, "-"))

def multiple_suffix_prefix_detector(prefix, suffix, text):
    clean_text = text.strip()
    has_prefix = clean_text.startswith(prefix)
    has_suffix = clean_text.endswith(suffix)
    p_len = len(prefix)
    s_len = len(suffix)
    if has_prefix and p_len>0:
        clean_text = clean_text[p_len:]
    if has_suffix and s_len>0:
        clean_text = clean_text[:-s_len]
    return clean_text

#better solution
def extraer_recurso_limpio(texto: str, prefijo: str, sufijo: str) -> str:
    limpio = texto.strip()

    if prefijo and limpio.startswith(prefijo):
        limpio = limpio[len(prefijo) :]

    if sufijo and limpio.endswith(sufijo):
        limpio = limpio[: -len(sufijo)]

    return limpio


print(multiple_suffix_prefix_detector('[DRAFT]_', '.bak', '  [DRAFT]_reporte_final.v2.bak  '))

resultado = extraer_recurso_limpio(
    "  [DRAFT]_reporte_final.v2.bak  ",
    "[DRAFT]_",
    ".bak",
)
print(resultado)
print("Exercise #3".center(50, "-"))
def manual_parser(multiline_text):
    split_text = multiline_text.split("\n")

    clean_list = [p.strip() if not p.startswith("#") else ""  for p in split_text]
    text_list = []

    for value in clean_list:
        if value:
            key_value = value.split(" = ")
            text_list.append(key_value)

    final_text = ""

    for duo in text_list:
        final_text += duo[0].ljust(15, " ") + " | "+duo[1].rjust(15, " ") + "\n"

    return final_text[:-1]

def better_manual_parser(multiline_text):
    split_text = multiline_text.split("\n")
    formatted_lines = []

    for line in split_text:
        clean_line = line.strip()
        if not clean_line or clean_line.startswith("#"):
            continue

        if "=" in clean_line:
            parts = clean_line.split("=", 1)
            key = parts[0].strip()
            value = parts[1].strip()
            formatted_lines.append(key.ljust(15) + " | " + value.rjust(15))

    return "\n".join(formatted_lines)

config_texto = """# Configuración del servicio de autenticación

    host = 127.0.0.1
    puerto = 8080

# Parámetros de sesión
    timeout_seg = 30
    modo_debug = true"""


print(manual_parser(config_texto))
print(better_manual_parser(config_texto))

print("Exercise #4".center(50, "-"))

def is_editorial_title(phrase):


    exceptions = (
        "a",
        "an",
        "the",
        "and",
        "but",
        "or",
        "for",
        "nor",
        "on",
        "at",
        "to",
        "from",
        "by",
        "in",
        "of",
)
    word_list= phrase.split()
    if not word_list:
        return False

    if not word_list[0].istitle():
        return False

    for i in range(1, len(word_list)):
        word = word_list[i]
        if word.lower() in exceptions:
            if not word.islower():
                return False
        else:
            if not word.istitle():
                return False

    return True

print(is_editorial_title("The Lord of the Rings"))

print("Exercise #5".center(50, "-"))

datos = [
    ["Servidor", "Puerto", "Estado"],
    ["web-01", "80", "Activo"],
    ["db-principal", "5432", "Activo"],
    ["cache-redis", "6379", "Mantenimiento"],
]

def table_printer(table):
    # wider_word = len(max((word for row in table for word in row), key=len, default=""))

    wider_col = [len(max(col, key=len)) for col in zip(*table)]
    print(wider_col)

    formatted_table = []

    for i in range(len(table)):
        formatted_row = []
        for j in range(len(table[i])):
            word = table[i][j]
            if word.isdecimal():
                formatted_row.append(word.rjust(wider_col[j], " "))
            else:
                formatted_row.append(word.ljust(wider_col[j], " "))
        formatted_table.append(" | ".join(formatted_row))


    # for row in table:
    #     formatted_row = []
    #     for word in row:
    #         if word.isdecimal():
    #             formatted_row.append(word.rjust(wider_word, " "))
    #         else:
    #             formatted_row.append(word.ljust(wider_word, " "))

    #     formatted_table.append(" | ".join(formatted_row))

    return "\n".join(formatted_table)

print(table_printer(datos))

print("Exercise #6".center(50, "-"))

def compact_spaces(text):
    if not text or text.isspace():
        return "Nothing to do"
    _text = " ".join(text.split())
    return _text

print(compact_spaces('  Hola\n\t   mundo   Python  '))
print(compact_spaces('       '))
print(compact_spaces("Hola    mundo   desde\t\tPython\n\n\n\nLinea   con    muchos  "
    " espacios\n\n   \nFinal"))

print("Exercise #7".center(50, "-"))

def pull_words(text):
    if not text or text.isspace():
        return "Nothing to do"
    words_list = text.split()

    return [word[2: -2] for word in words_list if (word.startswith("<<") and word.endswith(">>")) and (not word[2:].startswith("<") and not word[:-2].endswith(">")) and len(word)>4]

print(pull_words('inicio <<ALERTA_01>>> medio <<ALERTA_02>> fin'))

print("Exercise #8".center(50, "-"))

# print('cab_datos_bca'.strip("abc"))

def exact_cut_char(text, target):
    text_len = len(text)
    target_len = len(target)
    new_text = ""
    i = 0

    while i < text_len:
        letter = text[i]
        if target == text[i: target_len + i]:
            i = target_len+i
        else:
            new_text += letter
            i += 1
    return new_text


print(exact_cut_char('aaab_datos_aaab_asdf_aaabsdflk', 'aaab'))


def demonstrate_and_cut_edges(text, target):

    strip_result = text.strip("target")

    cut = text

    if target and cut.startswith(target):
        cut = cut[len(target):]
    if target and cut.endswith(target):
        cut = cut[:-len(target)]

    return f"By manual function: '{cut}', by strip: '{strip_result}'"

print(demonstrate_and_cut_edges('aaab_datos_aaab', 'aaab'))

print("Exercise #9".center(50, "-"))

text = "Hola\nMundo\t'OK' 'adios\'"
def show_ecaping_char(text):
    # chars = list(text)
    # for i in range(len(chars)):
    #     if "\\" in repr(chars[i]) or "'" in chars[i]:
    #         chars[i] = fr"\{chars[i]}"

    return repr(text)


print(show_ecaping_char(text))

def mostrar_escapado(texto):
    resultado = ""

    for ch in texto:
        if ch == "\\":
            resultado += "\\\\"
        elif ch == "\n":
            resultado += "\\n"
        elif ch == "\t":
            resultado += "\\t"
        elif ch == "'":
            resultado += "\\'"
        elif ch == '"':
            resultado += '\\"'
        else:
            resultado += ch

    return resultado

# --- Pruebas y verificación ---
entrada_ejemplo = "Hola\nMundo\t'OK' 'adios\'"
salida_funcion = mostrar_escapado(entrada_ejemplo)
literal_esperado = "Hola\\nMundo\\t\\'OK\\'"

print("Salida función :", salida_funcion)
print("Literal esperado:", literal_esperado)
print("¿Coinciden?    :", salida_funcion == literal_esperado)

print("---")
print(mostrar_escapado("Ruta: C:\\Temp\\file.txt y \"texto\""))

print("Exercise #10".center(50, "-"))

# import pyperclip

# text = "  paso 1:   \n   realizar tarea   \n  paso 2:  \n   revisar resultado   "
# pyperclip.copy(text)

# def process_clipboard():
#     text = pyperclip.paste().strip()
#     words_list = text.split("\n")

#     for i, line in enumerate(words_list):
#         words_list[i] = line.strip()
#         if ":" in words_list[i]:
#             words_list[i] = words_list[i].upper()


#     return "\n".join(words_list)
# print(process_clipboard())