# main.py

empleados = []

def registrar_empleado():
    nombre = input("Ingrese el nombre: ")
    salario = float(input("Ingrese el salario base: "))
    dias = int(input("Ingrese los días trabajados: "))

    empleado = {
        "nombre": nombre,
        "salario": salario,
        "dias": dias
    }

    empleados.append(empleado)
    print("Empleado registrado correctamente.\n")


def menu():
    while True:
        print("=== SISTEMA DE NÓMINA ===")
        print("1. Registrar Empleado")
        print("2. Calcular Nómina (No disponible aún)")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_empleado()
        elif opcion == "2":
            print("Función en desarrollo...\n")
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida\n")


menu()