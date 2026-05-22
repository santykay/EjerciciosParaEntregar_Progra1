contador_masculino = 0
contador_no_ia = 0

mayor_edad_masculino = 0
nombre_mayor = ""
tecnologia_mayor = ""

for i in range(10):

    nombre = input("Ingrese nombre: ")

    edad = int(input("Ingrese edad: "))

    while edad < 18:
        edad = int(input("Error. Reingrese edad: "))

    genero = input("Ingrese genero (Masculino/Femenino/Otro): ")

    while genero != "Masculino" and genero != "Femenino" and genero != "Otro":
        genero = input("Error. Reingrese genero: ")

    tecnologia = input("Ingrese tecnologia (IA/RV-RA/IOT): ")

    while tecnologia != "IA" and tecnologia != "RV-RA" and tecnologia != "IOT":
        tecnologia = input("Error. Reingrese tecnologia: ")

    # Punto 1

    if genero == "Masculino" and (tecnologia == "IOT" or tecnologia == "IA") and edad >= 25 and edad <= 50:
        contador_masculino += 1

    # Punto 2

    if tecnologia != "IA" and (genero != "Femenino" or (edad >= 33 and edad <= 40)):
        contador_no_ia += 1

    # Punto 3

    if genero == "Masculino":

        if edad > mayor_edad_masculino:

            mayor_edad_masculino = edad
            nombre_mayor = nombre
            tecnologia_mayor = tecnologia

porcentaje_no_ia = (contador_no_ia * 100) / 10

print("Cantidad masculino IA o IOT:", contador_masculino)
print("Porcentaje no IA:", porcentaje_no_ia, "%")
print("Empleado masculino de mayor edad:", nombre_mayor)
print("Tecnologia que voto:", tecnologia_mayor)