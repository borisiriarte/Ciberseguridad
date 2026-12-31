import logging
import os
from pathlib import Path
import math

os.chdir(rf"{os.getcwd()}\Scripts\Debugging" )
debuggin_folder_path = os.getcwd()

#_ ---------------------------------------------------
#_ 1. Configurar logging básico en consola con level=DEBUG y
#_    un formato que muestre fecha/hora, nivel y mensaje.
#_    Emite un mensaje de cada nivel: DEBUG, INFO, WARNING,
#_    ERROR y CRITICAL.
#_ ---------------------------------------------------
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     filename= rf"{debuggin_folder_path}\Logs\record_1.log"
# )

# def divide(a, b) -> float:
#     logging.debug(f"Intentando dividir dos numeros {a} entre {b}")
#     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
#         logging.critical(f"No es posible, y es peligroso")
#         return math.nan

#     if a > 200 or b <-6:
#         logging.warning(f"Numeros fuera de los limites admitidos")

#     return float(a / b)

# try:
#     result = divide(5,6)
#     logging.info(f"Division correcta, resultado: {result}")
#     divide(250, 2)
#     divide(5,"as")
#     divide(5,0)
# except ZeroDivisionError:
#     logging.error("No es posible dividir entre zero.")

#_ ---------------------------------------------------
#_ 2. Cambia el nivel de basicConfig a WARNING y vuelve a
#_    emitir los 5 niveles. Comprueba cuáles se muestran y
#_    cuáles se ocultan.
#_ ---------------------------------------------------
# # logging.basicConfig(
# #     level=logging.WARNING,
# #     format="%(asctime)s - %(levelname)s - %(message)s",
# #     filename= rf"{debuggin_folder_path}\Logs\record_2.log",
# #     force=True
# # )

# def divide_a(a, b) -> float:
#     logging.debug(f"Intentando dividir dos numeros {a} entre {b}")
#     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
#         logging.critical(f"No es posible, y es peligroso")
#         return math.nan

#     if a > 200 or b <-6:
#         logging.warning(f"Numeros fuera de los limites admitidos")

#     return float(a / b)

# try:
#     result = divide_a(5,6)
#     logging.info(f"Division correcta, resultado: {result}")
#     divide_a(250, 2)
#     divide_a(5,"as")
#     divide_a(5,0)
# except ZeroDivisionError:
#     logging.error("No es posible dividir entre zero.")
#_ ---------------------------------------------------
#_ 3. Configura logging para que guarde los registros en un
#_    archivo llamado 'practica.log' usando filename y
#_    encoding='utf-8'. Emite 3 mensajes con tildes o 'ñ' y
#_    verifica que el archivo se cree correctamente.
#_ ---------------------------------------------------
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     filename= rf"{debuggin_folder_path}\Logs\practica.log",
#     encoding="utf-8"
# )

# def creat_files_utf(msi, msw, mse):
#     logging.info(f"Mensaje exitoso: {msi}")
#     logging.warning(f"Es mensaje seria bueno echarle un ojo: {msw}")
#     logging.error(f"Error inminente por el mensaje: {mse}")

# creat_files_utf("Configuración iniciada", "Señal recibida", "Operación exitosa")

#_ ---------------------------------------------------
#_ 4. Usa pathlib (Path(__file__).parent / 'Logs') para
#_    crear una carpeta 'Logs' si no existe y guardar ahí
#_    'app.log' usando filemode='w' para que se limpie en
#_    cada ejecución.
#_ ---------------------------------------------------
folder_4_path = Path(__file__).parent
log_1_path = folder_4_path / "Debugging"/ "Logs_1"
log_1_path.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename= log_1_path / "app.log",
    # filemode= "w"
)

logging.warning("This shit is gonna break down")
#_ ---------------------------------------------------
#_ 5. Crea una función convertir_edad(texto: str) -> int que
#_    registre con logging.debug el valor recibido usando !r,
#_    intente convertirlo a int y capture ValueError con
#_    logging.error. Pruébala con '25', ' 30 ' y 'hola'.
#_ ---------------------------------------------------

def convert_age(text:str) -> int:
    logging.debug(f"Intentando convertir str a int: {text!r}")
    value = int(text)

    return value

try:
    p = convert_age("25")
    convert_age("30")
    convert_age("Hola")

except ValueError:
    logging.error("No se puedo convertir a numero entero")

#_ ---------------------------------------------------
#_ 6. Encuentra y corrige el bug de tipos: pide o define tres
#_    números como strings ('10', '20', '30') y calcula su
#_    suma correcta (60, no '102030'). Usa el depurador paso
#_    a paso o logging.debug para ver el tipo con type().
#_ ---------------------------------------------------

def type_bug_error(a:str , b:str, c:str) -> int:
    logging.debug(f"Antes: a={a!r} {type(a)}, b={b!r} {type(b)}, c={c!r} {type(c)} ")

    suma = int(a) + int(b) + int(c)
    logging.debug(f"Después -> suma={suma!r} {type(suma)}")

    return suma

type_bug_error("34", "54", "7")

#_ ---------------------------------------------------
#_ 7. Escribe una función validar_puerto(texto: str) -> int
#_    que convierta a entero y, si está fuera del rango
#_    1..65535, emita logging.warning y lance ValueError.
#_    Pruébala con '443', '0', '70000' y 'ssh'.
#_ ---------------------------------------------------

def validar_puerto(text:str) -> int:
    logging.debug(f"Intentando validar puerto {text!r}")
    puerto = int(text)

    if puerto < 1 or puerto > 65535:
        logging.warning(f"Puerto fuera de rango estandar: {puerto}")

    return puerto

try:
    p = validar_puerto("443")
    logging.info("-------------------------")
    logging.info(f"Puerto valido cargado: {p}")
    validar_puerto("0")
    validar_puerto("70000")
    validar_puerto("ssh")
except ValueError:
    logging.error("No se puedo validar el puerto")

#_ ---------------------------------------------------
#_ 8. Crea una función retirar(saldo, monto) usando assert
#_    para comprobar dos invariantes: que el saldo inicial no
#_    sea negativo y que el saldo final tampoco sea negativo.
#_    Captúrala con try/except AssertionError y ejecútala
#_    primero normal y luego desde terminal con: python -O
#_ ---------------------------------------------------
def withdraw_bank_balance(balance, amount):
    assert balance >= 0, f"Initial balance must be higher than zero"
    new_balance = balance - amount
    assert new_balance >= 0, f"Broken invariant: negative balance ({new_balance})"

    return new_balance

try:
    print("Remaining balance: ", withdraw_bank_balance(100, 30))
    withdraw_bank_balance(20,50)
except AssertionError as e:
    logging.warning(f"Failed assertion: {e}")

#_ ---------------------------------------------------
#_ 9. Escribe un bucle for de 1 a 1000 que acumule una suma
#_    aleatoria. Coloca un breakpoint condicional (sin if en
#_    el código, desde el editor) para detenerte únicamente
#_    cuando i == 500 e inspecciona el valor acumulado.
#_ ---------------------------------------------------
import random
suma = 0
for i in range(1, 1001):
    random_number = random.randint(2,45)
    suma += random_number


#_ ---------------------------------------------------
#_ 10. Crea una función dividir(a, b) y llámala con b=0 dentro
#_     de un try/except ZeroDivisionError. Registra el error
#_     completo usando logging.exception() y revisa que en el
#_     log aparezca el traceback completo.
#_ ---------------------------------------------------
def divide_2(a:float, b:float) -> float:
    return a/b

try:
    divide_2(23,0)
except ZeroDivisionError:

    logging.exception(f"Fallo en divide() usando logging.exception")


#_ ---------------------------------------------------
#_ 11. Repite el ejercicio anterior, pero esta vez usa
#_     traceback.format_exc() para guardar la traza completa
#_     en un archivo separado llamado 'errores_criticos.log'
#_     junto con un encabezado de fecha y hora.
#_ ---------------------------------------------------
import traceback
logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename= rf"{debuggin_folder_path}\Logs\errores_criticos.log",
    force=True
)
def divide_3(a:float, b:float) -> float:
    return a/b

try:
    divide_3(23,0)
except ZeroDivisionError:

    traza = traceback.format_exc()
    logging.error(f"Traza capturada manualmente:\n{traza}")


#_ ---------------------------------------------------
#_ 12. Escribe una función calcular_promedio(lista) y usa
#_     breakpoint() para abrir pdb en la terminal. Practica
#_     los comandos: n (next), s (step), p lista, c (continue)
#_     y q (quit) para encontrar un bug si la lista está vacía.
#_ ---------------------------------------------------

def calcular_promedio(lista):
    if not lista: return 0
    # breakpoint()
    avrg = sum(lista)/len(lista)
    return avrg

(calcular_promedio([1,6,4,3,2,6,2,1,7,8,2,9]))
(calcular_promedio([]))

#_ ---------------------------------------------------
#_ 13. Crea una función log_seguro(usuario, password, token)
#_     que registre el intento de inicio de sesión sin guardar
#_     la contraseña en texto plano y enmascarando el token
#_     (muestra solo los primeros 4 y últimos 4 caracteres).
#_ ---------------------------------------------------
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename= rf"{debuggin_folder_path}\Logs\errores_criticos_1.log",
    force=True
)

def log_seguro(user, password, token):
    enc_token = f"{token[:4]}...{token[-4:]}" if len(token) > 8 else "***"
    print(enc_token)

    logging.info(f"Login attemps, user={user} token={enc_token}")

log_seguro("Boris", "asdf123", "boris1098934aminadsa")


#_ ---------------------------------------------------
#_ 14. Simula una respuesta HTTP (dict con 'usuario', 'cookie',
#_     'api_key' y 'status'). Escribe una función que filtre y
#_     redacte las claves sensibles ('cookie', 'api_key',
#_     'password', 'token') reemplazando su valor por '***'
#_     antes de registrar el diccionario en el log.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 15. Implementa crear_logger(nombre, archivo, debug=False)
#_     usando logging.getLogger y RotatingFileHandler (tamaño
#_     máximo pequeño, ej. 500 bytes, backupCount=3). Genera
#_     suficientes logs en un bucle para comprobar que se
#_     crean los archivos rotados (.1, .2, .3).
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 16. Crea un script que use un modo 'dev' o 'prod' en una
#_     variable de configuración: en 'dev' muestra DEBUG en
#_     consola y archivo; en 'prod' solo guarda WARNING o
#_     superior en un archivo rotativo y silencia DEBUG.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 17. Demuestra el uso de logging.disable(logging.CRITICAL):
#_     emite logs antes, llama a logging.disable(logging.CRITICAL),
#_     emite más logs y luego reactívalos con
#_     logging.disable(logging.NOTSET). Verifica qué se guardó.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 18. Escribe una función que lea una lista de líneas de log
#_     simuladas (ej. 'INFO ...', 'ERROR ...', 'WARNING ...'),
#_     cuente cuántos mensajes hay de cada nivel y genere un
#_     resumen en un archivo 'reporte_logs.txt'.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 19. Crea una función procesar_archivo(ruta: Path) que:
#_     - Valide con assert que 'ruta' sea un objeto Path.
#_     - Registre inicio/fin con logging.info.
#_     - Si el archivo no existe o falla la lectura, capture
#_       la excepción con logging.exception() y devuelva None
#_       sin detener el resto del lote de archivos.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 20. Mini-proyecto integrador: construye un pipeline de
#_     verificación de puertos y credenciales ficticias que:
#_     - Use un logger rotativo en Logs/pipeline.log con
#_       formato timestamp + nivel + mensaje.
#_     - Permita alternar entre modo DEBUG y producción.
#_     - Parsee y valide una lista de puertos (incluyendo
#_       inválidos y fuera de rango) usando try/except.
#_     - Registre intentos de login enmascarando contraseñas,
#_       tokens y cookies.
#_     - Capture cualquier error inesperado con
#_       traceback.format_exc() o logging.exception() sin
#_       tumbar el pipeline completo.
#_     - Al finalizar, imprima y registre un resumen con total
#_       procesados, válidos, advertencias y errores.
#_ ---------------------------------------------------
