# EJERCICIO 3-1 

def mostrar_numero(numero):

    print("El numero es:", numero)


mostrar_numero(10)


# EJERCICIO 3-2 

def pedir_numero():

    numero = int(input("Ingrese un numero: "))

    return numero


numero_ingresado = pedir_numero()

print("Numero ingresado:", numero_ingresado)


# EJERCICIO 3-3

def es_par(numero):

    if numero % 2 == 0:
        return True
    else:
        return False


numero = int(input("Ingrese un numero: "))

resultado = es_par(numero)

print("Es par?:", resultado)


# EJERCICIO 3-4

def pedir_numero_rango(desde, hasta):

    numero = int(input(f"Ingrese un numero entre {desde} y {hasta}: "))

    while numero < desde or numero > hasta:

        numero = int(input("Error. Reingrese numero: "))

    return numero


numero_validado = pedir_numero_rango(1, 10)

print("Numero validado:", numero_validado)


# EJERCICIO 3-5

# Restar1(int, int)->int

def restar1(numero1, numero2):

    resultado = numero1 - numero2

    return resultado


# Restar2()->int

def restar2():

    numero1 = int(input("Ingrese primer numero: "))
    numero2 = int(input("Ingrese segundo numero: "))

    resultado = numero1 - numero2

    return resultado


# Restar3(int, int)

def restar3(numero1, numero2):

    resultado = numero1 - numero2

    print("Resultado:", resultado)


# Restar4()

def restar4():

    numero1 = int(input("Ingrese primer numero: "))
    numero2 = int(input("Ingrese segundo numero: "))

    resultado = numero1 - numero2

    print("Resultado:", resultado)


print(restar1(10, 5))

print(restar2())

restar3(20, 10)

restar4()


# EJERCICIO 3-6 

def pedir_numero_validado():

    numero = int(input("Ingrese un numero entre 10 y 100: "))

    while numero < 10 or numero > 100:

        numero = int(input("Error. Reingrese numero: "))

    return numero


def realizarDescuento(numero):

    descuento = numero * 0.05

    resultado = numero - descuento

    return resultado


numero1 = pedir_numero_validado()

resultado = realizarDescuento(numero1)

print("Resultado con descuento:", resultado)


# EJERCICIO 3-7 

def pedir_numero():

    numero = int(input("Ingrese un numero entre 10 y 100: "))

    while numero < 10 or numero > 100:

        numero = int(input("Error. Reingrese numero: "))

    return numero


def pedir_operacion():

    operacion = input("Ingrese operacion (s/r): ")

    while operacion != "s" and operacion != "r":

        operacion = input("Error. Reingrese operacion: ")

    return operacion


def calcular(numero1, numero2, operacion):

    if operacion == "s":
        resultado = numero1 + numero2
    else:
        resultado = numero1 - numero2

    return resultado


numero1 = pedir_numero()
numero2 = pedir_numero()

operacion = pedir_operacion()

resultado = calcular(numero1, numero2, operacion)

print("Resultado:", resultado)