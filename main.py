# Programa principal para gestionar el negocio Papeleria y tecnología doña Lupe

from funciones import *

def mostrar_menu():
    #Muestra el menú principal del sistema
    print("___________________________________________________________________")
    print("   Sistema de Gestión de Inventario")
    print("   Papelería y Tecnología Doña Lupe")
    print("___________________________________________________________________")
    print("1. Mostrar todos los productos")
    print("2. Agregar nuevo producto")
    print("3. Buscar producto por código")
    print("4. Actualizar precio")
    print("5. Actualizar existencia (stock)")
    print("6. Eliminar producto")
    print("7. Ver productos por categoría")
    print("8. Producto más caro")
    print("9. Producto más barato")
    print("0. Salir")
    print("___________________________________________________________________")

def main():
    #Función principal del programa
    print("¡Bienvenido al sistema de gestión papeleria y tecnología doña Lupe!")
    
    while True:
        mostrar_menu()
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            mostrar_productos()
            
        elif opcion == "2":
            agregar_producto()
       
        elif opcion == "3":
            print("\n___ BUSCAR PRODUCTO ___")
            codigo = input("Ingrese código del producto: ").strip().upper()
            producto = buscar_producto(codigo)
            
            if producto:
                print("\nProducto encontrado:")
                print(f"Código: {producto['codigo']}")
                print(f"Nombre: {producto['nombre']}")
                print(f"Categoría: {producto['categoria']}")
                print(f"Precio: Q{producto['precio']:.2f}")
                print(f"Existencia: {producto['existencia']} unidades")
            else:
                print(f"Producto con código {codigo} no encontrado.")
        
        elif opcion == "4":
            print("\n___ ACTUALIZAR PRECIO ___")
            codigo = input("Ingrese código del producto: ").strip()
            actualizar_precio(codigo)

        elif opcion == "5":
            print("\n___ ACTUALIZAR EXISTENCIA ___")
            codigo = input("Ingrese código del producto: ").strip()
            actualizar_existencia(codigo)
                
        elif opcion == "6":
            print("\n___ ELIMINAR PRODUCTO ___")
            codigo = input("Ingrese código del producto a eliminar: ").strip().upper()
            confirmar = input(f"¿Está seguro de eliminar el producto {codigo}? (s/n): ").strip().lower()
            if confirmar == 's':
                eliminar_producto(codigo)
            else:
                print("Operación cancelada.")
        
        elif opcion == "7":
            productos_por_categoria()
        
        elif opcion == "8":
            producto_mas_caro()
        
        elif opcion == "9":
            producto_mas_barato()

        
        elif opcion == "0":
            print("\n¡Gracias por usar el sistema! Hasta luego.")
            break
        
        else:
            print("Opción no válida. Intente de nuevo.")
        
        # Pausa para que el usuario pueda leer los resultados
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()