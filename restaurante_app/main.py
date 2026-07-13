from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante()
    
    while True:
        print("\n========================================")
        print("        SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto\n2. Listar productos\n3. Buscar producto")
        print("----------------------------------------")
        print("4. Registrar cliente\n5. Listar clientes\n6. Buscar cliente")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                nombre = input("Nombre: ")
                cat = input("Categoría: ")
                precio = float(input("Precio: "))
                nuevo_prod = Producto(nombre, cat, precio)
                restaurante.agregar_producto(nuevo_prod)
                print("Producto registrado.")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            for p in restaurante.listar_productos():
                print(p.mostrar_informacion())

        elif opcion == "3":
            busqueda = input("Nombre a buscar: ")
            for p in restaurante.buscar_producto(busqueda):
                print(p.mostrar_informacion())

        elif opcion == "4":
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            id_c = input("ID: ")
            restaurante.agregar_cliente(Cliente(nombre, correo, id_c))
            print("Cliente registrado.")

        elif opcion == "5":
            for c in restaurante.listar_clientes():
                print(c)

        elif opcion == "7":
            break

if __name__ == "__main__":
    main()