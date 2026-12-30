import logging
import os
from pathlib import Path

#_ ---------------------------------------------------
#_ 1. Registro con logging y niveles de importancia
#_ ---------------------------------------------------

os.chdir(rf"{os.getcwd()}\Scripts\Debugging" )
debuggin_folder_path = os.getcwd()


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename= rf"{debuggin_folder_path}\Logs\record.log"
)

def parsear_puerto(texto:str) -> int:
    logging.debug(f"Intentando convertir puerto: {texto!r}")
    puerto = int(texto)
    if puerto < 1 or puerto > 65535:
        logging.warning(f"Puerto fuera de rango estándar: {puerto} ")
    return puerto

try:
    p = parsear_puerto("8080")
    logging.info(f"Puerto válido cargado: {p}")
    parsear_puerto("abc")
except ValueError:
    logging.error("No se pudo convertir el puerto a entero.")

#_ ---------------------------------------------------
#_ 2. Depurador paso a paso y el bug clásico de tipos
#_ ---------------------------------------------------

# Bug típico: summar entradas como texto en vez de números
primero = "5"
segundo = "3"
tercero = "42"

# Mal: concatena -> '5342'
# Bien: convertir antes de operar
suma_str = primero + segundo + tercero
suma_int = int(primero) + int(segundo) + int(tercero)
print("Suma incorrecta: ", suma_str)
print("Suma correcta: ", suma_int)

#_ ---------------------------------------------------
#_ 3. Breakpoint en bucles largos
#_ ---------------------------------------------------

import random
heads = 0
for i in range(1, 1001):
    if random.randint(0,1) == 1:
        heads += 1
    if i == 500:
    # Coloca aquí el breakpoint para inspeccionar 'heads' a mitad de camino
        print("Halfway done! heads = ", heads)

print(f"Heads came up {heads} times")



#_ ---------------------------------------------------
#_ 4. Aserciones (assert) para invariantes
#_ ---------------------------------------------------

def retirar_saldo(saldo: float, monto: float) -> float:
    # Invariante del programador (no reemplaza validación de usuario,
    # porque `python -O script.py` desactiva todos los assert)
    assert saldo >= 0, f"El saldo inicial no puede ser negativo: {saldo}"
    nuevo_saldo = saldo - monto
    assert nuevo_saldo >= 0, f"Invariante rota: saldo negativo ({nuevo_saldo})"
    return nuevo_saldo

try:
    print("Saldo restante:", retirar_saldo(100, 30))
    retirar_saldo(20, 50)
except AssertionError as e:
    logging.warning(f"Aserción fallida: {e}")

#_ ---------------------------------------------------
#_ 5. Capturar el traceback sin perder el contexto
#_ ---------------------------------------------------

import traceback

def dividir(a: float, b: float) -> float:
    return a / b

try:
    dividir(10, 0)
except ZeroDivisionError:
    # Opción A: logging.exception() guarda el mensaje + traceback completo
    logging.exception("Fallo en dividir() usando logging.exception")

    # Opción B: traceback.format_exc() te da el texto para guardarlo donde quieras
    traza = traceback.format_exc()
    logging.error(f"Traza capturada manualmente:\n{traza}")

#_ ---------------------------------------------------
#_ 6. Apagar DEBUG en producción y usar archivo rotativo
#_ ---------------------------------------------------

from logging.handlers import RotatingFileHandler

def crear_logger_rotativo(nombre: str, archivo: Path, en_produccion: bool = True) -> logging.Logger:
    logger = logging.getLogger(nombre)
    logger.setLevel(logging.WARNING if en_produccion else logging.DEBUG)

    if not logger.handlers:
        handler = RotatingFileHandler(
            archivo,
            maxBytes=1024 * 1024,  # 1 MB por archivo
            backupCount=3,         # conserva hasta 3 archivos antiguos
            encoding="utf-8"
        )
        handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
        logger.addHandler(handler)
    return logger

# Ejemplo de uso (no se ejecuta DEBUG si en_produccion=True):
# logger_prod = crear_logger_rotativo("mi_app", Path(debuggin_folder_path) / "Logs" / "app.log", en_produccion=True)
# logger_prod.debug("Esto no se guarda en producción")
# logger_prod.warning("Esto sí se guarda en el log rotativo")

# Para silenciar por completo los logs de forma rápida (ej. al terminar pruebas):
# logging.disable(logging.CRITICAL)

#_ ---------------------------------------------------
#_ 7. Depuradores modernos y pdb con breakpoint()
#_ ---------------------------------------------------

def calcular_descuento(precio: float, porcentaje: float) -> float:
    # Descomenta la siguiente línea para abrir pdb en la terminal (Python 3.7+):
    # breakpoint()
    # Comandos básicos en pdb: n (next), s (step), p var (print), c (continue), q (quit)
    descuento = precio * (porcentaje / 100)
    return precio - descuento

print("Precio final:", calcular_descuento(200, 15))

#_ ---------------------------------------------------
#_ 8. Cuidado con logs en ciberseguridad
#_ ---------------------------------------------------

def autenticar(usuario: str, password: str, token: str) -> None:
    # MAL: nunca registrar contraseñas, tokens, cookies o API keys en texto plano
    # logging.debug(f"Login usuario={usuario} password={password} token={token}")

    # BIEN: enmascarar o omitir datos sensibles
    token_enmascarado = f"{token[:4]}...{token[-4:]}" if len(token) > 8 else "***"
    print(token_enmascarado)
    logging.info(f"Intento de login usuario={usuario} token={token_enmascarado}")

autenticar("admin", "S3cr3tP@ss!", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9")
