USUARIO = "alumno"
CLAVE = "python123"

def login():
    for intento in range(1, 4):
        usuario = input("Usuario: ").strip().lower()
        clave = input("Clave: ").strip()

        if usuario == USUARIO and clave == CLAVE:
            main()
            break
        print("Credenciales incorrectas")
    else:
        print("Acceso bloqueado")

def consultar_saldo(saldo):
    print(f"Saldo: ${saldo:.2f}")

def depositar(saldo):
    try:
        monto = float(input("Monto a depositar: "))
    except ValueError:
        print("Escribe un numero valido")
        return saldo
    if monto > 0:
        saldo = saldo + monto
        print(f"Depósito realizado: ${monto:.2f}")
    else:
        print("El monto debe ser mayor a 0")
    return saldo

def retirar(saldo):
    try:
        monto = float(input("Monto a retirar: "))
    except ValueError:
        print("Escribe un numero valido")
        return saldo
    if monto > 0 and monto <= saldo:
        saldo = saldo - monto
        print(f"Retiro realizado: ${monto:.2f}")
    elif monto > saldo:
        print("Fondos insuficientes")
    else:
        print("El monto debe ser mayor a 0")
    return saldo

def salir():
    print("Saliendo del cajero automático ...")

def mostrar_menu():
    print("Bienvenido al cajero automático ")
    print("1. Consultar saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Salir")
    return input("Opción: ").strip()

def main():
    saldo = 1000.0
    while True:
        opcion = mostrar_menu()
        if opcion == "1":
            consultar_saldo(saldo)
        elif opcion == "2":
            saldo = depositar(saldo)
        elif opcion == "3":
            saldo = retirar(saldo)
        elif opcion == "4":
            salir()
            break
        else:
            print("Opción inválida")
login()
