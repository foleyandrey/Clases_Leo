print("===============================================")
print("===========    AGENDA PERSONAL   ==============")
print("===============================================")

contactos = {}

def menu():
    print("\n1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")

while True:
    menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        telefono = input("Ingrese el teléfono: ")
        datos = input("Ingrese los datos del contacto: ")

        # Guardar contacto
        contactos[telefono] = datos

        print("Contacto agregado correctamente")

    elif opcion == "2":

        print("\n===== LISTA DE CONTACTOS =====")

        if len(contactos) == 0:
            print("No hay contactos registrados")
        else:
            for telefono, datos in contactos.items():
                print(f"Teléfono: {telefono} - Datos: {datos}")

    elif opcion == "3":

        buscar = input("Ingrese el teléfono del contacto a buscar: ")

        if buscar in contactos:
            print("\nInformación del contacto:")
            print(f"Teléfono: {buscar}")
            print(f"Datos: {contactos[buscar]}")
        else:
            print("Contacto no encontrado")

    elif opcion == "4":

        eliminar = input("Ingrese el teléfono del contacto a eliminar: ")

        if eliminar in contactos:
            del contactos[eliminar]
            print("Contacto eliminado correctamente")
        else:
            print("Contacto no encontrado")

    elif opcion == "5":

        print("Saliendo del programa")
        break

    else:
        print("Opción inválida")