#Contador de letras
frase = input("Ingresa una frase: ")
print("Hay ", len(frase), " letras en tu frase.")

while True:
    frase = input("Ingresa una frase: ")
    if frase.strip() == "":  # Verifica si la frase está vacía o solo tiene espacios
        print("⚠️ Advertencia: No ingresaste ninguna frase. Inténtalo de nuevo.\n")
        continue  # Vuelve a pedir la frase
    else:
        break  # Sale del bucle si la frase es válida

print("Hay", len(frase), "letras en tu frase.")