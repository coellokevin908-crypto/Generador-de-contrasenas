# Importamos el módulo 'string' para obtener conjuntos de caracteres como letras y números
import string

# Importamos el módulo 'secrets' para generar datos aleatorios de forma segura (ideal para contraseñas)
import secrets

# Definimos una función para generar la contraseña segura
def generar_contrasena(longitud=12, mayus=True, minus=True, nums=True, simbolos=True):
    # Inicializamos una cadena vacía para almacenar los caracteres posibles
    caracteres = ""

    # Si el usuario quiere incluir mayúsculas, las agregamos
    if mayus:
        caracteres += string.ascii_uppercase  # Letras A-Z

    # Si quiere incluir minúsculas, las agregamos
    if minus:
        caracteres += string.ascii_lowercase  # Letras a-z

    # Si quiere incluir números, los agregamos
    if nums:
        caracteres += string.digits           # Dígitos 0-9

    # Si quiere incluir símbolos, los agregamos
    if simbolos:
        caracteres += string.punctuation      # Símbolos especiales como !, @, #

    # Si no se seleccionó ningún tipo de carácter, lanzamos un error para que el usuario corrija
    if len(caracteres) == 0:
        raise ValueError("Debe seleccionar al menos un tipo de caracteres")

    # Generamos la contraseña seleccionando aleatoriamente caracteres seguros de la lista
    contraseña = ''.join(secrets.choice(caracteres) for _ in range(longitud))

    # Devolvemos la contraseña generada
    return contraseña

# Esta parte se ejecuta solo si corremos este archivo directamente
if __name__ == "__main__":
    print("=== Generador de Contraseñas Seguras ===")

    # Pedimos al usuario la longitud deseada para la contraseña y la convertimos a entero
    longitud = int(input("Ingresa la longitud de la contraseña: "))

    # Preguntamos si quiere incluir mayúsculas y convertimos la respuesta a True/False
    print("Incluye mayúsculas? (s/n): ", end="")
    mayus = input().lower() == "s"

    # Preguntamos si quiere incluir minúsculas
    print("Incluye minúsculas? (s/n): ", end="")
    minus = input().lower() == "s"

    # Preguntamos si quiere incluir números
    print("Incluye números? (s/n): ", end="")
    nums = input().lower() == "s"

    # Preguntamos si quiere incluir símbolos especiales
    print("Incluye símbolos? (s/n): ", end="")
    simbolos = input().lower() == "s"

    try:
        # Intentamos generar la contraseña con las opciones seleccionadas
        password = generar_contrasena(longitud, mayus, minus, nums, simbolos)

        # Mostramos la contraseña generada al usuario
        print("\nTu contraseña segura es:", password)

    except ValueError as e:
        # Si hubo un error (por ejemplo, ninguna opción seleccionada), mostramos el mensaje
        print("Error:", e)
