def sumar(a, b):

    return a + b


print(sumar(6, 5))

def calculadora():
    numer_list = []
    while True:
        entrada = input("Ingrese un número (Enter para terminar): ")
        if not entrada.strip():
            break
        try:
            numer_list.append(int(entrada))
        except ValueError:
            print("Por favor ingresa un número entero válido.")

    total = 0
    for num in numer_list:
        total += num

    return total




def calculadora_aritmetica(a: float, b: float, operacion: str) -> float:
    if operacion == "+":
        return a + b
    elif operacion == "-":
        return a - b
    elif operacion == "*":
        return a * b
    elif operacion == "/":
        if b == 0:
            raise ZeroDivisionError("No se puede dividir entre cero.")
        return a / b
    elif operacion == "//":
        if b == 0:
            raise ZeroDivisionError("No se puede dividir entre cero.")
        return a // b
    elif operacion == "%":
        if b == 0:
            raise ZeroDivisionError("No se puede calcular el módulo entre cero.")
        return a % b
    elif operacion == "**":
        return a ** b
    else:
        raise ValueError(f"Operación no válida: {operacion!r}")


print(calculadora_aritmetica(10, 3, "+"))
print(calculadora_aritmetica(10, 3, "//"))
print(calculadora_aritmetica(10, 3, "**"))


import winsound


def tocar_octava(duracion_ms: int = 300) -> None:
    """Reproduce las 8 notas (Do a Do) de la octava central en Windows."""
    notas = {
        "Do (C4)": 262,
        "Re (D4)": 294,
        "Mi (E4)": 330,
        "Fa (F4)": 349,
        "Sol (G4)": 392,
        "La (A4)": 440,
        "Si (B4)": 494,
        "Do (C5)": 523,
    }
    for nombre, freq in notas.items():
        print(f"Tocando {nombre} - {freq} Hz")
        winsound.Beep(freq, duracion_ms)


# Descomenta para probar:
tocar_octava()


def teclado_interactivo(duracion_ms: int = 250) -> None:
    """Lee una tecla desde input() y reproduce la nota correspondiente ('q' para salir)."""
    mapa_teclas = {
        "a": ("Do (C4)", 262),
        "s": ("Re (D4)", 294),
        "d": ("Mi (E4)", 330),
        "f": ("Fa (F4)", 349),
        "g": ("Sol (G4)", 392),
        "h": ("La (A4)", 440),
        "j": ("Si (B4)", 494),
        "k": ("Do (C5)", 523),
    }
    print("Teclas: a=Do, s=Re, d=Mi, f=Fa, g=Sol, h=La, j=Si, k=Do5 | q=salir")
    while True:
        tecla = input("Tecla: ").strip().lower()
        if tecla == "q":
            break
        if tecla in mapa_teclas:
            nombre, freq = mapa_teclas[tecla]
            print(f"♪ {nombre} ({freq} Hz)")
            winsound.Beep(freq, duracion_ms)
        else:
            print("Tecla no asignada.")


# Descomenta para probar:
teclado_interactivo()
