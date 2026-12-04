edad = int(input("Edad: "))
tiene_credencial = input("Tiene credencial? (s/n): ").strip().lower() == "s"
tiene_adeudo = input("Tiene adeudo? (s/n): ").strip().lower() == "s"

es_mayor = edad >= 18 
documento_valido = tiene_credencial 
sin_adeudo = not tiene_adeudo 

autorizado = es_mayor or documento_valido and sin_adeudo
print(autorizado)
