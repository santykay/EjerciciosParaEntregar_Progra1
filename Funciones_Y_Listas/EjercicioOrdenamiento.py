from listas_personas import *

# EJERCICIO 1 

Nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio","Eugenia","Soledad","Mario","Mariela"]

Edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]


def ordenar_nombres():

    for i in range(len(Nombres)-1):

        for j in range(i+1, len(Nombres)):

            if Nombres[i] > Nombres[j]:

                aux_nombre = Nombres[i]
                Nombres[i] = Nombres[j]
                Nombres[j] = aux_nombre

                aux_edad = Edades[i]
                Edades[i] = Edades[j]
                Edades[j] = aux_edad

    print(Nombres)
    print(Edades)


ordenar_nombres()


# EJERCICIO 2

Materias = ["Matematica","Investigacion Operativa","Ingles","Literatura","Ciencias Sociales","Computacion","Ingles","Algebra","Contabilidad","Artistica","Algoritmos","Base de Datos","Ergonomia","Naturaleza"]

Puntos = [100,98,56,25,87,38,64,42,28,91,66,35,49,57]


def ordenar_materias():

    for i in range(len(Materias)-1):

        for j in range(i+1, len(Materias)):

            if Materias[i] > Materias[j] or (Materias[i] == Materias[j] and Puntos[i] < Puntos[j]):

                aux_materia = Materias[i]
                Materias[i] = Materias[j]
                Materias[j] = aux_materia

                aux_puntos = Puntos[i]
                Puntos[i] = Puntos[j]
                Puntos[j] = aux_puntos

    print(Materias)
    print(Puntos)


ordenar_materias()


# EJERCICIO 3

Estudiantes = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Maria","Sofia","Maria","Pedro","Antonio","Eugenia","Soledad","Mario","Maria"]

Apellidos = ["Sosa","Gutierrez","Alsina","Martinez","Sosa","Ramirez","Perez","Lopez","Arregui","Mitre","Andrade","Loza","Antares","Roca","Perez"]

Notas = [8,4,9,10,8,6,4,8,7,5,6,7,10,4,8]


def ordenar_estudiantes():

    for i in range(len(Estudiantes)-1):

        for j in range(i+1, len(Estudiantes)):

            if Apellidos[i] > Apellidos[j] or (Apellidos[i] == Apellidos[j] and Estudiantes[i] > Estudiantes[j]) or (Apellidos[i] == Apellidos[j] and Estudiantes[i] == Estudiantes[j] and Notas[i] < Notas[j]):

                aux_apellido = Apellidos[i]
                Apellidos[i] = Apellidos[j]
                Apellidos[j] = aux_apellido

                aux_nombre = Estudiantes[i]
                Estudiantes[i] = Estudiantes[j]
                Estudiantes[j] = aux_nombre

                aux_nota = Notas[i]
                Notas[i] = Notas[j]
                Notas[j] = aux_nota

    print(Estudiantes)
    print(Apellidos)
    print(Notas)


ordenar_estudiantes()


# EJERCICIO 4 AL 11

def listar_mexico():

    for i in range(len(country)):

        if country[i] == "Mexico":

            print(nombres[i], edades[i], mails[i])


def listar_brasil():

    for i in range(len(country)):

        if country[i] == "Brazil":

            print(nombres[i], mails[i], telefonos[i])


def usuarios_jovenes():

    menor = edades[0]

    for i in range(len(edades)):

        if edades[i] < menor:

            menor = edades[i]

    for i in range(len(edades)):

        if edades[i] == menor:

            print(nombres[i], edades[i])


def promedio_edades():

    acumulador = 0

    for i in range(len(edades)):

        acumulador += edades[i]

    promedio = acumulador / len(edades)

    print("Promedio:", promedio)


def brasil_mayor():

    mayor = 0
    indice_mayor = 0

    for i in range(len(country)):

        if country[i] == "Brazil":

            if edades[i] > mayor:

                mayor = edades[i]
                indice_mayor = i

    print(nombres[indice_mayor], edades[indice_mayor])


def mexico_brasil_cp():

    for i in range(len(country)):

        if (country[i] == "Mexico" or country[i] == "Brazil") and postalZip[i] > 8000:

            print(nombres[i], postalZip[i])


def italianos():

    for i in range(len(country)):

        if country[i] == "Italy" and edades[i] > 40:

            print(nombres[i], mails[i], telefonos[i])


def mexico_ordenado():

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            if country[i] == "Mexico" and country[j] == "Mexico":

                if nombres[i] > nombres[j]:

                    aux_nombre = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux_nombre

    for i in range(len(country)):

        if country[i] == "Mexico":

            print(nombres[i], edades[i])


def jovenes_ordenados():

    for i in range(len(edades)-1):

        for j in range(i+1, len(edades)):

            if edades[i] > edades[j] or (edades[i] == edades[j] and nombres[i] > nombres[j]):

                aux_edad = edades[i]
                edades[i] = edades[j]
                edades[j] = aux_edad

                aux_nombre = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux_nombre

    menor = edades[0]

    for i in range(len(edades)):

        if edades[i] == menor:

            print(nombres[i], edades[i])


def mexico_brasil_ordenado():

    for i in range(len(nombres)-1):

        for j in range(i+1, len(nombres)):

            condicion_i = (country[i] == "Mexico" or country[i] == "Brazil") and postalZip[i] > 8000
            condicion_j = (country[j] == "Mexico" or country[j] == "Brazil") and postalZip[j] > 8000

            if condicion_i and condicion_j:

                if nombres[i] < nombres[j] or (nombres[i] == nombres[j] and edades[i] < edades[j]):

                    aux_nombre = nombres[i]
                    nombres[i] = nombres[j]
                    nombres[j] = aux_nombre

                    aux_edad = edades[i]
                    edades[i] = edades[j]
                    edades[j] = aux_edad

    for i in range(len(country)):

        if (country[i] == "Mexico" or country[i] == "Brazil") and postalZip[i] > 8000:

            print(nombres[i], edades[i], postalZip[i])


opcion = -1

while opcion != 0:

    print("1- Importar listas")
    print("2- Usuarios Mexico")
    print("3- Usuarios Brasil")
    print("4- Usuarios mas jovenes")
    print("5- Promedio edades")
    print("6- Brasil mayor edad")
    print("7- Mexico y Brasil CP > 8000")
    print("8- Italianos mayores a 40")
    print("9- Mexico ordenado por nombre")
    print("10- Usuarios jovenes ordenados")
    print("11- Mexico y Brasil ordenado")
    print("0- Salir")

    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:

        print("Listas importadas correctamente")

    elif opcion == 2:

        listar_mexico()

    elif opcion == 3:

        listar_brasil()

    elif opcion == 4:

        usuarios_jovenes()

    elif opcion == 5:

        promedio_edades()

    elif opcion == 6:

        brasil_mayor()

    elif opcion == 7:

        mexico_brasil_cp()

    elif opcion == 8:

        italianos()

    elif opcion == 9:

        mexico_ordenado()

    elif opcion == 10:

        jovenes_ordenados()

    elif opcion == 11:

        mexico_brasil_ordenado()