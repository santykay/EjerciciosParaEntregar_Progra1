total_bruto = 0
total_final = 0
compra_mas_cara = 0

contador_efectivo = 0
contador_tarjeta = 0
contador_transferencia = 0

total_unidades = 0
suma_precios = 0

for i in range(25):

    tipo_de_producto = input("Ingrese tipo de producto (alimento/limpieza/perfumeria): ")

    while tipo_de_producto != "alimento" and tipo_de_producto != "limpieza" and tipo_de_producto != "perfumeria":
        tipo_de_producto = input("Error. Ingrese tipo valido: ")

    cantidad = int(input("Ingrese cantidad de unidades (1-20): "))

    while cantidad < 1 or cantidad > 20:
        cantidad = int(input("Error. Reingrese cantidad: "))

    precio = float(input("Ingrese precio unitario: "))

    while precio <= 0:
        precio = float(input("Error. Reingrese precio: "))

    forma_pago = input("Ingrese forma de pago (efectivo/tarjeta/transferencia): ")

    while forma_pago != "efectivo" and forma_pago != "tarjeta" and forma_pago != "transferencia":
        forma_pago = input("Error. Reingrese forma de pago: ")

    subtotal = cantidad * precio

    total_bruto += subtotal

    total_unidades += cantidad

    suma_precios += precio

    if forma_pago == "efectivo":
        subtotal = subtotal * 0.95
        contador_efectivo += 1

    elif forma_pago == "tarjeta":

        contador_tarjeta += 1

        if subtotal > compra_mas_cara:
            compra_mas_cara = subtotal

    else:
        contador_transferencia += 1

    total_final += subtotal

if total_unidades > 400:
    total_final = total_final * 0.80

elif total_unidades > 200:
    total_final = total_final * 0.90

promedio_precios = suma_precios / 25

if contador_efectivo > contador_tarjeta and contador_efectivo > contador_transferencia:
    forma_mas_usada = "efectivo"

elif contador_tarjeta > contador_transferencia:
    forma_mas_usada = "tarjeta"

else:
    forma_mas_usada = "transferencia"

print("Importe bruto:", total_bruto)
print("Importe final:", total_final)
print("Compra mas cara con tarjeta:", compra_mas_cara)
print("Promedio de precios:", promedio_precios)
print("Forma de pago mas usada:", forma_mas_usada)
