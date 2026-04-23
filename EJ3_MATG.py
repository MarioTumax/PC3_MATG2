#Mario Tumax
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))

if num2 == 0:
    print("No se puede dividir por 0")
else:
    division = num1 / num2
    print("La division es " + division)