a = float(input("Ingrese el primer número: "))
b = float(input("Ingrese el segundo número: "))

print("Operaciones: 1.Suma 2.Resta 3.Multiplicación 4.División")
op = int(input("Seleccione una operación: "))

if op == 1:
    print("Resultado:", a + b)
elif op == 2:
    print("Resultado:", a - b)
elif op == 3:
    print("Resultado:", a * b)
elif op == 4:
    print("Resultado:", a / b)
else:
    print("Opción no válida")
