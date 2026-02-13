# servicios/inventario.py

from modelos.producto import Producto


class Inventario:
    """
    Clase encargada de gestionar los productos.
    """

    def __init__(self):
        self.productos = []  # Lista principal de almacenamiento

    def añadir_producto(self, producto):
        """
        Añade un producto validando que el ID no esté repetido.
        """
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print(" Error: Ya existe un producto con ese ID.")
                return False

        self.productos.append(producto)
        print(" Producto añadido correctamente.")
        return True

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto por ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print(" Producto eliminado correctamente.")
                return True

        print(" Producto no encontrado.")
        return False

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza cantidad o precio de un producto.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)

                print(" Producto actualizado correctamente.")
                return True

        print(" Producto no encontrado.")
        return False

    def buscar_producto(self, nombre):
        """
        Busca productos por coincidencia parcial de nombre.
        """
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)

        return resultados

    def mostrar_productos(self):
        """
        Muestra todos los productos.
        """
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n Lista de productos:")
            for p in self.productos:
                print(p)
