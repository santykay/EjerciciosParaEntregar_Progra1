# EJERCICIO 1
# Suma de numeros naturales

def sumar_naturales(numero:int)->int:

    if numero == 0:
        return 0
    else:
        return numero + sumar_naturales(numero - 1)


resultado = sumar_naturales(5)

print(resultado)


# EJERCICIO 2
# Potencia recursiva

def calcular_potencia(base:int, exponente:int)->int:

    if exponente == 0:
        return 1
    else:
        return base * calcular_potencia(base, exponente - 1)


resultado = calcular_potencia(2, 3)

print(resultado)


# EJERCICIO 3
# Suma de digitos

def sumar_digitos(numero:int)->int:

    if numero < 10:
        return numero
    else:
        return (numero % 10) + sumar_digitos(numero // 10)


resultado = sumar_digitos(1234)

print(resultado)


# EJERCICIO 4
# Fibonacci

def fibonacci(numero:int)->int:

    if numero == 0:
        return 0

    elif numero == 1:
        return 1

    else:
        return fibonacci(numero - 1) + fibonacci(numero - 2)


numero = int(input("Ingrese numero: "))

resultado = fibonacci(numero)

print("Fibonacci:", resultado)