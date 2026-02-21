import json
import os
from modelos.producto import Producto

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                with open(self.archivo, "w") as f:
                    json.dump({}, f)
                print("Archivo creado automáticamente.")

            with open(self.archivo, "r") as f:
                self.productos = json.load(f)
                print("Inventario cargado correctamente.")

        except FileNotFoundError:
            print("Archivo no encontrado. Se creará uno nuevo.")
            self.productos = {}

        except PermissionError:
            print("No tienes permisos para leer el archivo.")

        except json.JSONDecodeError:
            print("Archivo corrupto. Se iniciará vacío.")
            self.productos = {}

        except Exception as e:
            print(f"Error inesperado: {e}")

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                json.dump(self.productos, f, indent=4)
            print("Cambios guardados correctamente.")

        except PermissionError:
            print("No tienes permisos para escribir en el archivo.")

        except Exception as e:
            print(f"Error inesperado al guardar: {e}")

    def agregar_producto(self, nombre, cantidad, precio):
        if nombre in self.productos:
            print("Producto ya existe.")
        else:
            producto = Producto(nombre, cantidad, precio)
            self.productos[nombre] = producto.to_dict()
            self.guardar_en_archivo()
            print("Producto añadido.")

    def actualizar_producto(self, nombre, cantidad, precio):
        if nombre in self.productos:
            self.productos[nombre] = {
                "cantidad": cantidad,
                "precio": precio
            }
            self.guardar_en_archivo()
            print("Producto actualizado.")
        else:
            print("Producto no encontrado.")

    def eliminar_producto(self, nombre):
        if nombre in self.productos:
            del self.productos[nombre]
            self.guardar_en_archivo()
            print("🗑 Producto eliminado.")
        else:
            print("Producto no encontrado.")

    def mostrar_productos(self):
        if not self.productos:
            print(" Inventario vacío.")
        else:
            for nombre, datos in self.productos.items():
                print(f"{nombre} - Cantidad: {datos['cantidad']} - Precio: ${datos['precio']}")