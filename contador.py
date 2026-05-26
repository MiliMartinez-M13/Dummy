#Contador de letras
frase = input("Ingresa una frase: ")
print("Hay ", len(frase), " letras en tu frase.")

while True:
    frase = input("Ingresa una frase: ")
    if frase.strip() == "":
        print("⚠️ ADVERTENCIA: No ingresaste ninguna frase. Inténtalo de nuevo.\n")
        continue  
    else:
        break  

print("Hay", len(frase), "letras en tu frase.")
