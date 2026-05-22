from listas_personas import *

# EJERCICIO 1 

def cargar_nombres()->list:

    lista_nombres = []

    for i in range(10):

        nombre = input("Ingrese nombre: ")

        lista_nombres.append(nombre)

    return lista_nombres


resultado = cargar_nombres()

print(resultado)


# EJERCICIO 2

def cargar_numeros()->list:

    lista = [0,0,0,0,0,0,0,0,0,0]

    posicion = int(input("Ingrese posicion (0-9): "))

    numero = int(input("Ingrese numero: "))

    lista[posicion] = numero

    return lista


resultado = cargar_numeros()

print(resultado)


# EJERCICIO 3

def pedir_numeros_rango(desde:int, hasta:int)->list:

    lista = []

    for i in range(10):

        numero = int(input("Ingrese numero: "))

        while numero < desde or numero > hasta:

            numero = int(input("Error. Reingrese numero: "))

        lista.append(numero)

    return lista


resultado = pedir_numeros_rango(1,100)

print(resultado)


# EJERCICIO 4

def buscar_numero(lista:list, numero:int)->bool:

    for i in range(len(lista)):

        if lista[i] == numero:
            return True

    return False


numeros = [1,5,7,9]

resultado = buscar_numero(numeros, 7)

print(resultado)


# EJERCICIO 5

Nombres = ["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio","Eugenia","Soledad","Mario","Mariela"]

edades_lista = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]


def buscar_menor(lista_edades:list)->int:

    menor = lista_edades[0]

    for i in range(len(lista_edades)):

        if lista_edades[i] < menor:

            menor = lista_edades[i]

    return menor


menor_edad = buscar_menor(edades_lista)

for i in range(len(edades_lista)):

    if edades_lista[i] == menor_edad:

        print(Nombres[i], edades_lista[i])


# EJERCICIO 6 

def mostrar_nombres(lista:list):

    for i in range(len(lista)):

        print(lista[i])


mostrar_nombres(nombres)


# EJERCICIO 7, 8 y 9

def listar_usuarios_mexico():

    for i in range(len(country)):

        if country[i] == "Mexico":

            print(nombres[i], edades[i], mails[i])


def listar_usuarios_brasil():

    for i in range(len(country)):

        if country[i] == "Brazil":

            print(nombres[i], mails[i], telefonos[i])


def usuarios_mas_jovenes():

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


def brasil_mayor_edad():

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


def italianos_mayores():

    for i in range(len(country)):

        if country[i] == "Italy" and edades[i] > 40:

            print(nombres[i], mails[i], telefonos[i])


opcion = -1

while opcion != 0:

    print("1- Usuarios Mexico")
    print("2- Usuarios Brasil")
    print("3- Usuarios mas jovenes")
    print("4- Promedio edades")
    print("5- Brasil mayor edad")
    print("6- Mexico y Brasil CP > 8000")
    print("7- Italianos mayores a 40")
    print("0- Salir")

    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:

        listar_usuarios_mexico()

    elif opcion == 2:

        listar_usuarios_brasil()

    elif opcion == 3:

        usuarios_mas_jovenes()

    elif opcion == 4:

        promedio_edades()

    elif opcion == 5:

        brasil_mayor_edad()

    elif opcion == 6:

        mexico_brasil_cp()

    elif opcion == 7:

        italianos_mayores()