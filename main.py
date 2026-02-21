from servicios.inventario import Inventario

def menu():
    inventario = Inventario()

    while True:
        print("\n1. Agregar")
        print("2. Actualizar")
        print("3. Eliminar")
        print("4. Mostrar")
        print("5. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inventario.agregar_producto(nombre, cantidad, precio)

        elif opcion == "2":
            nombre = input("Nombre: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            inventario.actualizar_producto(nombre, cantidad, precio)

        elif opcion == "3":
            nombre = input("Nombre: ")
            inventario.eliminar_producto(nombre)

        elif opcion == "4":
            inventario.mostrar_productos()

        elif opcion == "5":
            break

if __name__ == "__main__":
    menu()
