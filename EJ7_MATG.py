#Mario Tumax
renta = int(input("Ingrese su renta anual: "))
if renta < 10000:
    impuestos = renta *0.5
    tramos_impositivos = renta - impuestos
    print("El descuento es del 5%: ",impuestos)
    print("El tipo impositivo que le corresponde es de: ",tramos_impositivos)
elif renta >= 10000 and renta <=20000:
    impuestos = renta * 0.15
    tramos_impositivos = renta - impuestos
    print("El descuento es del 15%: ", impuestos)
    print("El tipo impositivo que le corresponde es de: ", tramos_impositivos)
elif renta > 20000 and renta <=35000:
    impuestos = renta * 0.20
    tramos_impositivos = renta - impuestos
    print("El descuento es del 20%: ", impuestos)
    print("El tipo impositivo que le corresponde es de: ", tramos_impositivos)
elif renta > 35000 and renta <=60000:
    impuestos = renta * 0.30
    tramos_impositivos = renta - impuestos
    print("El descuento es del 30%: ", impuestos)
    print("El tipo impositivo que le corresponde es de: ", tramos_impositivos)
elif renta > 60000:
    impuestos = renta * 0.45
    tramos_impositivos = renta - impuestos
    print("El descuento es del 45%: ", impuestos)
    print("El tipo impositivo que le corresponde es de: ", tramos_impositivos)