from funciones import (
    cargar_datos,
    registrar_ruta,
    mostrar_rutas,
    modificar_ruta,
    eliminar_ruta,
    registrar_bus,
    mostrar_buses,
    modificar_bus,
    eliminar_bus,
    asignar_bus_a_ruta,
    consultar_historial,
    reporte_general
)


def menu_rutas():
    while True:
        print("\n======== GESTIÓN DE RUTAS ===========")
        print("1. Registrar ruta")
        print("2. Ver rutas")
        print("3. Modificar ruta")
        print("4. Eliminar ruta")
        print("5. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_ruta()
        elif opcion == "2":
            mostrar_rutas()
        elif opcion == "3":
            modificar_ruta()
        elif opcion == "4":
            eliminar_ruta()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.\n")


def menu_buses():
    while True:
        print("\n===== GESTIÓN DE BUSES =====")
        print("1. Registrar bus")
        print("2. Ver buses")
        print("3. Modificar bus")
        print("4. Eliminar bus")
        print("5. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_bus()
        elif opcion == "2":
            mostrar_buses()
        elif opcion == "3":
            modificar_bus()
        elif opcion == "4":
            eliminar_bus()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.\n")


def menu_asignaciones():
    while True:
        print("\n===== ASIGNACIONES =====")
        print("1. Asignar bus a ruta")
        print("2. Consultar historial de asignaciones")
        print("3. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            asignar_bus_a_ruta()
        elif opcion == "2":
            consultar_historial()
        elif opcion == "3":
            break
        else:
            print("Opción no válida.\n")


def menu_reportes():
    while True:
        print("\n===== REPORTES Y CONSULTAS =====")
        print("1. Reporte general")
        print("2. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            reporte_general()
        elif opcion == "2":
            break
        else:
            print("Opción no válida.\n")


def menu_principal():
    cargar_datos()

    while True:
        print("\n===========================================")
        print(" SISTEMA DE GESTIÓN DE RUTAS Y BUSES")
        print(" Empresa: Transporte Integral del Valle S.A.S.")
        print("===========================================")
        print("1. Gestión de rutas")
        print("2. Gestión de buses")
        print("3. Asignaciones")
        print("4. Reportes y consultas")
        print("5. Salir")
        print("===========================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_rutas()
        elif opcion == "2":
            menu_buses()
        elif opcion == "3":
            menu_asignaciones()
        elif opcion == "4":
            menu_reportes()
        elif opcion == "5":
            print("Saliendo del sistema... Gracias.")
            break
        else:
            print("Opción no válida. Intente nuevamente.\n")
## Punto de entrada del programa


menu_principal()

