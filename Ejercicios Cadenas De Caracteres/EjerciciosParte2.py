# EJERCICIO 1 

def contar_vocales(cadena:str)->list:

    matriz = [
        ["a",0],
        ["e",0],
        ["i",0],
        ["o",0],
        ["u",0]
    ]

    for i in range(len(cadena)):

        if cadena[i] == "a":
            matriz[0][1] += 1

        elif cadena[i] == "e":
            matriz[1][1] += 1

        elif cadena[i] == "i":
            matriz[2][1] += 1

        elif cadena[i] == "o":
            matriz[3][1] += 1

        elif cadena[i] == "u":
            matriz[4][1] += 1

    return matriz


resultado = contar_vocales("murcielaguito")

print(resultado)


# EJERCICIO 2

def buscar_caracter(cadena:str, caracter:str)->int:

    for i in range(len(cadena)):

        if cadena[i] == caracter:

            return i

    return -1


resultado = buscar_caracter("python", "t")

print(resultado)


#  EJERCICIO 3

def es_palindromo(cadena:str)->bool:

    invertida = ""

    for i in range(len(cadena)-1, -1, -1):

        invertida += cadena[i]

    if cadena == invertida:

        return True

    else:

        return False


resultado = es_palindromo("neuquen")

print(resultado)


#  EJERCICIO 4

def suprimir_repetidos(cadena:str)->str:

    nueva_cadena = ""

    for i in range(len(cadena)):

        if cadena[i] not in nueva_cadena:

            nueva_cadena += cadena[i]

    return nueva_cadena


resultado = suprimir_repetidos("Hooola")

print(resultado)


# EJERCICIO 5 

def eliminar_vocales(cadena:str)->str:

    nueva_cadena = ""

    for i in range(len(cadena)):

        if cadena[i] != "a" and cadena[i] != "e" and cadena[i] != "i" and cadena[i] != "o" and cadena[i] != "u":

            nueva_cadena += cadena[i]

    return nueva_cadena


resultado = eliminar_vocales("Hola")

print(resultado)


# EJERCICIO 6 

def contar_subcadena(cadena:str, subcadena:str)->int:

    contador = 0

    largo = len(subcadena)

    for i in range(len(cadena) - largo + 1):

        parte = ""

        for j in range(i, i + largo):

            parte += cadena[j]

        if parte == subcadena:

            contador += 1

    return contador


resultado = contar_subcadena("El pan del panadero", "pan")

print(resultado)