#Mario Tumax

pizza = input("¿Quieres pizza vegetariana? (si/no): ").lower()

if pizza == "si":
    print("/*/*/*/ Ingredientes /*/*/*/")
    print("1. Pimiento")
    print("2. Tofu")
    ingrediente = int(input("Seleccione un ingrediente"))
    if ingrediente == 1:
        print("Lo ingredientes de su pizza son: mozzarella, tomate, Pimiento")
    elif ingrediente == 2:
        print("Lo ingredientes de su pizza son: mozzarella, tomate, Tofu")
    else:
        print("Opcion no valida")
elif pizza == "no":
    print("/*/*/*/ Ingredientes /*/*/*/")
    print("1. Peperoni")
    print("2. Salmon")
    print("3. Jamon")
    ingrediente = int(input("Seleccione un ingrediente: "))
    if ingrediente == 1:
        print("Lo ingredientes de su pizza son: mozzarella, tomate, Peperoni")
    elif ingrediente == 2:
        print("Lo ingredientes de su pizza son: mozzarella, tomate, Salmon")
    elif ingrediente ==3:
        print("Lo ingredientes de su pizza son: mozzarella, tomate, Jamon")
    else:
        print("Opcion no valida")


