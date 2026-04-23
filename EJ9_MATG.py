#Mario Tumax

edad = int(input("Ingrese su edad: "))

if edad<4:
    print("Puede entrar Gratis")
elif edad >=4 and edad <=18:
    print("Debes pagar 5$")
elif edad >18:
    print("Debes pagar 10$")