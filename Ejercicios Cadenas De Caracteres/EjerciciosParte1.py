# EJERCICIO 1

def contar_letra(cadena:str, letra:str)->int:

    contador = 0

    for i in range(len(cadena)):

        if cadena[i] == letra:

            contador += 1

    return contador


resultado = contar_letra("hola", "o")

print(resultado)


# EJERCICIO 2 

def recortar_cadena(cadena:str, inicio:int, fin:int)->str:

    if inicio >= 0 and fin < len(cadena) and inicio <= fin:

        retorno = ""

        for i in range(inicio, fin + 1):

            retorno += cadena[i]

        return retorno

    else:

        return "Posiciones invalidas"


resultado = recortar_cadena("programacion", 2, 6)

print(resultado)


# EJERCICIO 3

def char_at(cadena:str, indice:int)->str:

    if indice >= 0 and indice < len(cadena):

        return cadena[indice]

    else:

        return "Posicion invalida"


resultado = char_at("python", 3)

print(resultado)