contador_elite_plano = 0

menor_edad = 0
nombre_menor = ""
categoria_menor = ""
bandera_menor = True

contador_experto = 0

acumulador_edad_avanzado = 0
contador_avanzado = 0

contador_plano = 0
contador_liftado = 0
contador_cortado = 0

contador_jugadores = 0

seguir = "si"

while seguir == "si":

    nombre = input("Ingrese nombre del jugador: ")

    edad = int(input("Ingrese edad: "))

    while edad < 0:
        edad = int(input("Error. Reingrese edad: "))

    puntos = int(input("Ingrese cantidad de puntos: "))

    while puntos < 0 or puntos > 60:
        puntos = int(input("Error. Reingrese puntos: "))

    partidos_ganados = int(input("Ingrese partidos ganados: "))

    while partidos_ganados < 0 or partidos_ganados > 35:
        partidos_ganados = int(input("Error. Reingrese partidos ganados: "))

    saque = input("Ingrese tipo de saque (plano/liftado/cortado): ")

    while saque != "plano" and saque != "liftado" and saque != "cortado":
        saque = input("Error. Reingrese saque: ")

    categoria = input("Ingrese categoria (elite/experto/avanzado): ")

    while categoria != "elite" and categoria != "experto" and categoria != "avanzado":
        categoria = input("Error. Reingrese categoria: ")

    contador_jugadores += 1

    # Punto 1

    if categoria == "elite" and saque == "plano" and edad >= 19 and edad <= 25:
        contador_elite_plano += 1

    # Punto 2

    if puntos > 50:

        if bandera_menor == True or edad < menor_edad:

            menor_edad = edad
            nombre_menor = nombre
            categoria_menor = categoria

            bandera_menor = False

    # Punto 3

    if categoria == "experto":
        contador_experto += 1

    # Punto 4

    if categoria == "avanzado":

        acumulador_edad_avanzado += edad
        contador_avanzado += 1

    # Punto 5

    if categoria == "elite":

        if saque == "plano":
            contador_plano += 1

        elif saque == "liftado":
            contador_liftado += 1

        else:
            contador_cortado += 1

    seguir = input("Desea ingresar otro jugador? (si/no): ")

porcentaje_experto = (contador_experto * 100) / contador_jugadores

if contador_avanzado > 0:
    promedio_avanzado = acumulador_edad_avanzado / contador_avanzado
else:
    promedio_avanzado = 0

if contador_plano > contador_liftado and contador_plano > contador_cortado:
    saque_mas_usado = "plano"

elif contador_liftado > contador_cortado:
    saque_mas_usado = "liftado"

else:
    saque_mas_usado = "cortado"

print("Cantidad elite con saque plano:", contador_elite_plano)
print("Jugador menor edad con mas de 50 puntos:", nombre_menor)
print("Categoria:", categoria_menor)
print("Porcentaje expertos:", porcentaje_experto, "%")
print("Promedio edad avanzados:", promedio_avanzado)
print("Saque mas usado en elite:", saque_mas_usado)