numero = int(input("Leer numero: "))
hexadecimal = ""
if numero == 0:
    print("0")
else:
    while numero > 0:
        residuo = numero % 16
        hexadecimal = "0123456789ABCDEF"[residuo] + hexadecimal
        numero = numero // 16
    print(hexadecimal)
