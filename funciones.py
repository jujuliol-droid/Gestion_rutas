import json

rutas = []
buses = []
asignaciones = []

ARCHIVO = "datos.json"


def cargar_datos():
    global rutas, buses, asignaciones

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            rutas = datos["rutas"]
            buses = datos["buses"]
            asignaciones = datos["asignaciones"]
    except FileNotFoundError:
        rutas = []
        buses = []
        asignaciones = []


def guardar_datos():
    datos = {
        "rutas": rutas,
        "buses": buses,
        "asignaciones": asignaciones
    }

    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def buscar_ruta(id_ruta):
    for ruta in rutas:
        if ruta["id"] == id_ruta:
            return ruta
    return None


def buscar_bus(id_bus):
    for bus in buses:
        if bus["id"] == id_bus:
            return bus
    return None


def registrar_ruta():
    print("\n=== REGISTRO DE RUTA ===")

    id_ruta = input("ID de la ruta: ")

    if buscar_ruta(id_ruta) is not None:
        print("Ya existe una ruta con ese ID.\n")
        return

    origen = input("Origen: ")
    paradas = input("Paradas intermedias separadas por comas: ")
    destino = input("Destino: ")

    ruta = {
        "id": id_ruta,
        "origen": origen,
        "paradas": paradas,
        "destino": destino
    }

    rutas.append(ruta)
    guardar_datos()

    print("Ruta registrada correctamente.\n")


def mostrar_rutas():
    print("\n=== RUTAS REGISTRADAS ===")

    if len(rutas) == 0:
        print("No hay rutas registradas.\n")
    else:
        for ruta in rutas:
            print(f"ID: {ruta['id']}")
            print(f"Origen: {ruta['origen']}")
            print(f"Paradas: {ruta['paradas']}")
            print(f"Destino: {ruta['destino']}")
            print("----------------------")


def modificar_ruta():
    print("\n=== MODIFICAR RUTA ===")

    id_ruta = input("Ingrese el ID de la ruta: ")
    ruta = buscar_ruta(id_ruta)

    if ruta is None:
        print("La ruta no existe.\n")
        return

    print("Deje vacío el campo que no desea modificar.")

    nuevo_origen = input("Nuevo origen: ")
    nuevas_paradas = input("Nuevas paradas: ")
    nuevo_destino = input("Nuevo destino: ")

    if nuevo_origen != "":
        ruta["origen"] = nuevo_origen

    if nuevas_paradas != "":
        ruta["paradas"] = nuevas_paradas

    if nuevo_destino != "":
        ruta["destino"] = nuevo_destino

    guardar_datos()
    print("Ruta modificada correctamente.\n")


def eliminar_ruta():
    print("\n=== ELIMINAR RUTA ===")

    id_ruta = input("Ingrese el ID de la ruta: ")
    ruta = buscar_ruta(id_ruta)

    if ruta is None:
        print("La ruta no existe.\n")
        return

    rutas.remove(ruta)

    guardar_datos()
    print("Ruta eliminada correctamente.\n")


def registrar_bus():
    print("\n=== REGISTRO DE BUS ===")

    id_bus = input("ID del bus: ")

    if buscar_bus(id_bus) is not None:
        print("Ya existe un bus con ese ID.\n")
        return

    marca = input("Marca: ")
    modelo = input("Modelo: ")
    anio = input("Año: ")
    dueno = input("Dueño: ")
    conductor = input("Conductor: ")

    bus = {
        "id": id_bus,
        "marca": marca,
        "modelo": modelo,
        "anio": anio,
        "dueno": dueno,
        "conductor": conductor
    }

    buses.append(bus)
    guardar_datos()

    print("Bus registrado correctamente.\n")


def mostrar_buses():
    print("\n=== BUSES REGISTRADOS ===")

    if len(buses) == 0:
        print("No hay buses registrados.\n")
    else:
        for bus in buses:
            print(f"ID: {bus['id']}")
            print(f"Marca: {bus['marca']}")
            print(f"Modelo: {bus['modelo']}")
            print(f"Año: {bus['anio']}")
            print(f"Dueño: {bus['dueno']}")
            print(f"Conductor: {bus['conductor']}")
            print("----------------------")


def modificar_bus():
    print("\n=== MODIFICAR BUS ===")

    id_bus = input("Ingrese el ID del bus: ")
    bus = buscar_bus(id_bus)

    if bus is None:
        print("El bus no existe.\n")
        return

    print("Deje vacío el campo que no desea modificar.")

    nueva_marca = input("Nueva marca: ")
    nuevo_modelo = input("Nuevo modelo: ")
    nuevo_anio = input("Nuevo año: ")
    nuevo_dueno = input("Nuevo dueño: ")
    nuevo_conductor = input("Nuevo conductor: ")

    if nueva_marca != "":
        bus["marca"] = nueva_marca

    if nuevo_modelo != "":
        bus["modelo"] = nuevo_modelo

    if nuevo_anio != "":
        bus["anio"] = nuevo_anio

    if nuevo_dueno != "":
        bus["dueno"] = nuevo_dueno

    if nuevo_conductor != "":
        bus["conductor"] = nuevo_conductor

    guardar_datos()
    print("Bus modificado correctamente.\n")


def eliminar_bus():
    print("\n=== ELIMINAR BUS ===")

    id_bus = input("Ingrese el ID del bus: ")
    bus = buscar_bus(id_bus)

    if bus is None:
        print("El bus no existe.\n")
        return

    buses.remove(bus)

    guardar_datos()
    print("Bus eliminado correctamente.\n")


def asignar_bus_a_ruta():
    print("\n=== ASIGNAR BUS A RUTA ===")

    id_ruta = input("ID de la ruta: ")
    id_bus = input("ID del bus: ")

    ruta = buscar_ruta(id_ruta)
    bus = buscar_bus(id_bus)

    if ruta is None:
        print("La ruta no existe.\n")
        return

    if bus is None:
        print("El bus no existe.\n")
        return

    asignacion = {
        "ruta": id_ruta,
        "bus": id_bus
    }

    asignaciones.append(asignacion)
    guardar_datos()

    print("Bus asignado correctamente a la ruta.\n")

def modificar_asignacion():
    print("\n=== MODIFICAR ASIGNACIÓN ===")

    id_ruta = input("Ingrese el ID de la ruta: ")
    id_bus = input("Ingrese el ID del bus: ")

    for asignacion in asignaciones:

        if asignacion["ruta"] == id_ruta and asignacion["bus"] == id_bus:

            print("Deje vacío el campo que no desea modificar.")

            nueva_ruta = input("Nuevo ID de ruta: ")
            nuevo_bus = input("Nuevo ID de bus: ")

            if nueva_ruta != "":
                asignacion["ruta"] = nueva_ruta

            if nuevo_bus != "":
                asignacion["bus"] = nuevo_bus

            guardar_datos()

            print("Asignación modificada correctamente.\n")
            return

    print("La asignación no existe.\n")

def eliminar_asignacion():
    print("\n=== ELIMINAR ASIGNACIÓN ===")

    id_ruta = input("Ingrese el ID de la ruta: ")
    id_bus = input("Ingrese el ID del bus: ")

    for asignacion in asignaciones:

        if asignacion["ruta"] == id_ruta and asignacion["bus"] == id_bus:

            asignaciones.remove(asignacion)

            guardar_datos()

            print("Asignación eliminada correctamente.\n")
            return

    print("La asignación no existe.\n")

def consultar_historial():
    print("\n=== ASIGNACIONES REGISTRADAS ===")

    if len(asignaciones) == 0:
        print("No hay asignaciones registradas.\n")
    else:
        for asignacion in asignaciones:
            print(f"Ruta: {asignacion['ruta']} - Bus: {asignacion['bus']}")


def reporte_general():
    print("\n=== REPORTE GENERAL ===")
    print(f"Total de rutas registradas: {len(rutas)}")
    print(f"Total de buses registrados: {len(buses)}")
    print(f"Total de asignaciones realizadas: {len(asignaciones)}\n")

