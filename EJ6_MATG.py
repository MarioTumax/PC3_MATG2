#Mario Tumax

nombre = input("Ingrese su nombre: ").capitalize()
sexo = input("Ingrese su sexo (M/F): ").upper()

if sexo == "F" and nombre < "M" or sexo == "M" and nombre >= "M":
    print("Usted esta en el grupo A")
else:
    print("Usted esta en el grupo B")