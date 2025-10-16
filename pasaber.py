# Calculadora básica
print("=== CALCULADORA SIMPLE ===")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = int(input("Elige una opción (1-4): "))

num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))

if opcion == 1:
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")
elif opcion == 2:
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")
elif opcion == 3:
    resultado = num1 * num2
    print(f"Resultado: {num1} × {num2} = {resultado}")
elif opcion == 4:
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} ÷ {num2} = {resultado}")
    else:
        print("Error: No se puede dividir entre cero")
else:
    print("Opción inválida")
