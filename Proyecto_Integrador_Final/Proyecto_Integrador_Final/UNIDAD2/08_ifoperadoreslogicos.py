edad = int(input("Edad: "))
tiene_credencial = input("Tiene credencial? (s/n): ").strip().lower() == "s"
tiene_adeudo = input("Tiene adeudo? (s/n): ").strip().lower() == "s"

if edad >= 18:
    es_mayor=True
else:
    es_mayor=False

documento_valido = tiene_credencial
sin_adeudo = not tiene_adeudo
if es_mayor and documento_valido and sin_adeudo:
    autorizado = True
else:
    autorizado = False
       
autorizado = es_mayor and documento_valido and sin_adeudo
print(autorizado)
