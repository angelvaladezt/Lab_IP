n = int(input("Proporciona un numero: "))

if n <= 1:
    print("No es primo")
else:
    i = 2
    es_primo = True
    while i < n:
        if n % i == 0:
            es_primo = False
            break
        i += 1

    if es_primo:
        print("Es primo")
    else:
        print("No es primo")
