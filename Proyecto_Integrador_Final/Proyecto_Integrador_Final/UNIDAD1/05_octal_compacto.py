numero = int(input("Leer numero: "))
octal = ""
if numero == 0:
    print("0")
else:
    while numero > 0:
        octal, numero = str(numero % 8) + octal, numero // 8
    print(octal)
