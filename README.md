# Generador-de-contrasenas

# Generador de Contraseñas Seguras

## Descripción del Proyecto
Este proyecto consiste en un **generador de contraseñas seguras** desarrollado en Python, que permite a los usuarios crear contraseñas aleatorias con diferentes configuraciones: mayúsculas, minúsculas, números y símbolos. El programa refleja cómo las nuevas tecnologías y la programación contribuyen a la seguridad de la información en la sociedad.

---

## Principales funcionalidades
1. Permite **definir la longitud** de la contraseña (mínimo 6 caracteres).  
2. Permite **seleccionar los tipos de caracteres** a incluir:  
   - Letras mayúsculas  
   - Letras minúsculas  
   - Números  
   - Símbolos  
3. **Valida la entrada del usuario** para asegurar que cumpla con los criterios de seguridad.  
4. Genera la contraseña utilizando **`secrets.choice`**, garantizando una generación **aleatoria y segura**.  
5. Muestra la contraseña final al usuario junto con un mensaje sobre la importancia de la seguridad digital.  

---

## Objetivo del Programa
El objetivo es **visualizar cómo la programación y las nuevas tecnologías pueden aplicarse para proteger la información**, desarrollando soluciones prácticas que tengan un impacto positivo en la sociedad.

---

## Datos del Grupo / Autor
- Nombre del estudiante: Kevin Coello Núñez  
- Código: 1751505882  
- Correo: kecoellonu@uide.edu.ec  
- Teléfono: 0979375526  

---

## Fecha de Creación
- 21 de diciembre de 2025  

---

## Código del Proyecto

```python
import string
import secrets

def generar_contrasena(longitud=12, mayus=True, minus=True, nums=True, simbolos=True):
    """
    Genera una contraseña segura según los parámetros especificados:
    - longitud: número de caracteres de la contraseña
    - mayus: incluir letras mayúsculas
    - minus: incluir letras minúsculas
    - nums: incluir números
    - simbolos: incluir símbolos especiales
    """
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
        raise ValueError("Debe seleccionar al menos un tipo de caracteres")

    # Generamos la contraseña de forma segura
    contraseña = ''.join(secrets.choice(caracteres) for _ in range(longitud))
    return contraseña

if __name__ == "__main__":
    print("=== Generador de Contraseñas Seguras ===\n")
    print("Este programa permite crear contraseñas fuertes para proteger tus cuentas y datos.\n")

    # Validamos la longitud ingresada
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
        mayus = input("Incluye mayúsculas? (s/n): ").lower() == "s"
        minus = input("Incluye minúsculas? (s/n): ").lower() == "s"
        nums = input("Incluye números? (s/n): ").lower() == "s"
        simbolos = input("Incluye símbolos? (s/n): ").lower() == "s"

        if mayus or minus or nums or simbolos:
            break
        else:
            print("Debes seleccionar al menos un tipo de caracter para la contraseña. Intenta de nuevo.")

    try:
        password = generar_contrasena(longitud, mayus, minus, nums, simbolos)
        print("\nTu contraseña segura es:", password)

        # Mensaje final del proyecto
        print("\n¡Listo! Esta contraseña refleja cómo las nuevas tecnologías nos ayudan a proteger nuestra información de manera segura, mostrando la importancia de la programación en soluciones prácticas para la sociedad.")

    except ValueError as e:
        print("Error:", e)
