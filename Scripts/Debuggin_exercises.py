import logging
import os
from pathlib import Path

#_ ---------------------------------------------------
#_ 1. Configurar logging básico en consola con level=DEBUG y
#_    un formato que muestre fecha/hora, nivel y mensaje.
#_    Emite un mensaje de cada nivel: DEBUG, INFO, WARNING,
#_    ERROR y CRITICAL.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 2. Cambia el nivel de basicConfig a WARNING y vuelve a
#_    emitir los 5 niveles. Comprueba cuáles se muestran y
#_    cuáles se ocultan.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 3. Configura logging para que guarde los registros en un
#_    archivo llamado 'practica.log' usando filename y
#_    encoding='utf-8'. Emite 3 mensajes con tildes o 'ñ' y
#_    verifica que el archivo se cree correctamente.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 4. Usa pathlib (Path(__file__).parent / 'Logs') para
#_    crear una carpeta 'Logs' si no existe y guardar ahí
#_    'app.log' usando filemode='w' para que se limpie en
#_    cada ejecución.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 5. Crea una función convertir_edad(texto: str) -> int que
#_    registre con logging.debug el valor recibido usando !r,
#_    intente convertirlo a int y capture ValueError con
#_    logging.error. Pruébala con '25', ' 30 ' y 'hola'.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 6. Encuentra y corrige el bug de tipos: pide o define tres
#_    números como strings ('10', '20', '30') y calcula su
#_    suma correcta (60, no '102030'). Usa el depurador paso
#_    a paso o logging.debug para ver el tipo con type().
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 7. Escribe una función validar_puerto(texto: str) -> int
#_    que convierta a entero y, si está fuera del rango
#_    1..65535, emita logging.warning y lance ValueError.
#_    Pruébala con '443', '0', '70000' y 'ssh'.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 8. Crea una función retirar(saldo, monto) usando assert
#_    para comprobar dos invariantes: que el saldo inicial no
#_    sea negativo y que el saldo final tampoco sea negativo.
#_    Captúrala con try/except AssertionError y ejecútala
#_    primero normal y luego desde terminal con: python -O
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 9. Escribe un bucle for de 1 a 1000 que acumule una suma
#_    aleatoria. Coloca un breakpoint condicional (sin if en
#_    el código, desde el editor) para detenerte únicamente
#_    cuando i == 500 e inspecciona el valor acumulado.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 10. Crea una función dividir(a, b) y llámala con b=0 dentro
#_     de un try/except ZeroDivisionError. Registra el error
#_     completo usando logging.exception() y revisa que en el
#_     log aparezca el traceback completo.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 11. Repite el ejercicio anterior, pero esta vez usa
#_     traceback.format_exc() para guardar la traza completa
#_     en un archivo separado llamado 'errores_criticos.log'
#_     junto con un encabezado de fecha y hora.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 12. Escribe una función calcular_promedio(lista) y usa
#_     breakpoint() para abrir pdb en la terminal. Practica
#_     los comandos: n (next), s (step), p lista, c (continue)
#_     y q (quit) para encontrar un bug si la lista está vacía.
#_ ---------------------------------------------------


#_ ---------------------------------------------------
#_ 13. Crea una función log_seguro(usuario, password, token)
#_     que registre el intento de inicio de sesión sin guardar
#_     la contraseña en texto plano y enmascarando el token
#_     (muestra solo los primeros 4 y últimos 4 caracteres).
#_ ---------------------------------------------------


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
