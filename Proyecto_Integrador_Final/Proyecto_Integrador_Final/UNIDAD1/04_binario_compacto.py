numero = int(input("Leer numero: "))
binario = ""
if numero == 0:
    print("0")
else:
    while numero > 0:
        binario, numero = str(numero % 2) + binario, numero // 2
    print(binario)
