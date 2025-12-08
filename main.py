import string
import secrets

def generar_contrasena(longitud=12, mayus=True, minus=True, nums=True, simbolos=True):
    # Creamos la cadena de caracteres posibles
    caracteres = ""

    if mayus:
        caracteres += string.ascii_uppercase
    if minus:
        caracteres += string.ascii_lowercase
    if nums:
        caracteres += string.digits
    if simbolos:
        caracteres += string.punctuation

    if len(caracteres) == 0:
        # Si no se seleccionó ningún tipo de caracter, lanzamos un error
        raise ValueError("Debe seleccionar al menos un tipo de caracteres")

    # Generamos la contraseña usando secrets.choice que es seguro para contraseñas
    contraseña = ''.join(secrets.choice(caracteres) for _ in range(longitud))
    return contraseña

if __name__ == "__main__":
    print("=== Generador de Contraseñas Seguras ===")

    # Validamos la longitud usando un ciclo while hasta que el usuario ingrese un número válido
    while True:
        try:
            longitud = int(input("Ingresa la longitud de la contraseña (mínimo 6): "))
            if longitud < 6:
                print("Por seguridad, la longitud mínima es 6. Intenta de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Debes ingresar un número entero.")

    # Validamos que el usuario seleccione al menos un tipo de caracter
    while True:
        mayus = input("Incluye mayusculas? (s/n): ").lower() == "s"
        minus = input("Incluye minusculas? (s/n): ").lower() == "s"
        nums = input("Incluye numeros? (s/n): ").lower() == "s"
        simbolos = input("Incluye simbolos? (s/n): ").lower() == "s"

        if mayus or minus or nums or simbolos:
            break
        else:
            print("Debes seleccionar al menos un tipo de caracter para la contraseña. Intenta de nuevo.")

    try:
        # Generamos la contraseña con las opciones seleccionadas
        password = generar_contrasena(longitud, mayus, minus, nums, simbolos)
        print("\nTu contraseña segura es:", password)

    except ValueError as e:
        print("Error:", e)
