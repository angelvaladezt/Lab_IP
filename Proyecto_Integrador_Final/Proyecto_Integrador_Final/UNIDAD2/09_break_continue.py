corte = int(input("En que numero se corta: "))

for numero in [4, 7, 9, 12]:
    if numero == corte:
        break
    print("con break", numero)

for numero in [4, 7, 9, 12]:
    if numero == corte:
        continue
    print("con continue", numero)
