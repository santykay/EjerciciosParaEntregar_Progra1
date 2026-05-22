# EJERCICIO 1 

def calcular_area_rectangulo(base, altura):

    area = base * altura

    return area


resultado = calcular_area_rectangulo(5, 4)

print("Area:", resultado)


# EJERCICIO 2

def calcular_area_circulo(radio):

    area = 3.14 * (radio * radio)

    return area


resultado = calcular_area_circulo(3)

print("Area circulo:", resultado)


# EJERCICIO 3

def verificar_par_impar(numero):

    if numero % 2 == 0:
        print("El numero es par")
    else:
        print("El numero es impar")


verificar_par_impar(8)


# EJERCICIO 4

def es_par(numero):

    if numero % 2 == 0:
        return True
    else:
        return False


resultado = es_par(5)

print(resultado)


# EJERCICIO 5

def buscar_maximo(numero1, numero2, numero3):

    maximo = numero1

    if numero2 > maximo:
        maximo = numero2

    if numero3 > maximo:
        maximo = numero3

    return maximo


resultado = buscar_maximo(5, 9, 3)

print("Maximo:", resultado)


# EJERCICIO 6

def calcular_potencia(base, exponente):

    resultado = base ** exponente

    return resultado


resultado = calcular_potencia(2, 3)

print("Potencia:", resultado)


# EJERCICIO 7

def es_primo(numero):

    contador_divisores = 0

    for i in range(1, numero + 1):

        if numero % i == 0:
            contador_divisores += 1

    if contador_divisores == 2:
        return True
    else:
        return False


resultado = es_primo(7)

print(resultado)


# EJERCICIO 8 

def mostrar_primos(numero):

    contador_primos = 0

    for i in range(1, numero + 1):

        if es_primo(i) == True:

            print(i)

            contador_primos += 1

    return contador_primos


cantidad = mostrar_primos(20)

print("Cantidad primos:", cantidad)


# EJERCICIO 9

def tabla_multiplicar(numero, inicio = 1, fin = 10):

    for i in range(inicio, fin + 1):

        print(numero, "x", i, "=", numero * i)


tabla_multiplicar(5)


# EJERCICIO 10 

def pedir_entero():

    numero = int(input("Ingrese numero entero: "))

    return numero


# EJERCICIO 11

def pedir_flotante():

    numero = float(input("Ingrese numero flotante: "))

    return numero


# EJERCICIO 12

def pedir_cadena():

    cadena = input("Ingrese texto: ")

    return cadena


# EJERCICIO 13 

def pedir_entero_validado(desde, hasta):

    numero = int(input("Ingrese numero entero: "))

    while numero < desde or numero > hasta:

        numero = int(input("Error. Reingrese numero: "))

    return numero


def pedir_flotante_validado(desde, hasta):

    numero = float(input("Ingrese numero flotante: "))

    while numero < desde or numero > hasta:

        numero = float(input("Error. Reingrese numero: "))

    return numero


def pedir_cadena_validada(opcion1, opcion2):

    cadena = input("Ingrese texto: ")

    while cadena != opcion1 and cadena != opcion2:

        cadena = input("Error. Reingrese texto: ")

    return cadena