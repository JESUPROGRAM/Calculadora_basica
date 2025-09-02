import math

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre 0"
    return a / b

def potencia(a, b):
    return a ** b

def raiz_cuadrada(a):
    return math.sqrt(a)

def menu():
    print("\n--- CALCULADORA BÁSICA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Salir")

while True:
    menu()
    opcion = input("Elige una opción: ")

    if opcion == "7":
        print("¡Hasta luego!")
        break

    if opcion == "6":
        num = float(input("Número: "))
        print("Resultado:", raiz_cuadrada(num))
    else:
        try:
            num1 = float(input("Primer número: "))
            num2 = float(input("Segundo número: "))

            if opcion == "1":
                print("Resultado:", sumar(num1, num2))
            elif opcion == "2":
                print("Resultado:", restar(num1, num2))
            elif opcion == "3":
                print("Resultado:", multiplicar(num1, num2))
            elif opcion == "4":
                print("Resultado:", dividir(num1, num2))
            elif opcion == "5":
                print("Resultado:", potencia(num1, num2))
            else:
                print("Opción no válida")
        except ValueError:
            print("Por favor, ingresa solo números.")