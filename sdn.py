# main.py (versión mejorada)

empleados = []

SALARIO_MINIMO = 1300000
AUX_TRANSPORTE = 160000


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


def calcular_nomina():
    if len(empleados) == 0:
        print("No hay empleados registrados.\n")
        return

    for emp in empleados:
        salario_base = emp["salario"]
        dias = emp["dias"]

        # Pago proporcional
        pago = (salario_base / 30) * dias

        # Auxilio de transporte
        if salario_base < (2 * SALARIO_MINIMO):
            pago += AUX_TRANSPORTE

        # Descuento 8%
        descuento = pago * 0.08
        total = pago - descuento

        print(f"\nEmpleado: {emp['nombre']}")
        print(f"Pago bruto: {pago:.2f}")
        print(f"Descuento: {descuento:.2f}")
        print(f"Total a pagar: {total:.2f}")


def menu():
    while True:
        print("=== SISTEMA DE NÓMINA ===")
        print("1. Registrar Empleado")
        print("2. Calcular Nómina")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_empleado()
        elif opcion == "2":
            calcular_nomina()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida\n")


menu()