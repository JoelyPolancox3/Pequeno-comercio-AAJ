#Todas las operaciones del negocio
#Papeleria y tecnología doña Lupe

from datos import productos

# 1.Mostrar todos los productos
def mostrar_productos():
    #Muestra todos los productos en formato legible
    if len(productos) == 0:
        print("No hay productos registrados.")
        return
    
    print("___________________________________________________________________")
    print("___ Lista de Productos Registrados ___")
    print("="*60)
    
    for producto in productos:
        print(f"Código: {producto['codigo']}")
        print(f"Nombre: {producto['nombre']}")
        print(f"Categoría: {producto['categoria']}")
        print(f"Precio: {producto['precio']:.2f}")
        print(f"Existencia: {producto['existencia']} unidades")
    print("___________________________________________________________________")


# 2.Agregar un nuevo producto
def agregar_producto():
    
    print("\n___ Agregar Nuevo Producto ___")
    
    # validar codigo
    while True:
        codigo = input("Código del producto: ").strip().upper()
        
        if not codigo:
            print("codigo no puede estar vacio.")
            continue
        if " " in codigo:
            print("codigo sin espacios.")
            continue
        if not codigo.isalnum():
            print("solo letras y numeros.")
            continue
        
        existe = False
        for p in productos:
            if p["codigo"] == codigo:
                existe = True
                break
        if existe:
            print(f"codigo {codigo} ya existe.")
            continue
        
        break
    
    # validar nombre
    while True:
        nombre = input("Nombre del producto: ").strip()
        
        if not nombre:
            print("nombre no puede estar vacio.")
            continue
        if len(nombre) < 2:
            print("nombre debe tener al menos 2 caracteres.")
            continue
        if not all(c.isalpha() or c.isspace() for c in nombre):
            print("nombre solo puede contener letras y espacios.")
            continue
        
        break
    
    # validar categoria
    while True:
        categoria = input("Categoría: ").strip()
        
        if not categoria:
            print("categoria no puede estar vacia.")
            continue
        if not all(c.isalpha() or c.isspace() for c in categoria):
            print("categoria solo puede contener letras y espacios.")
            continue
        
        break
    
    # validar precio
    while True:
        precio_input = input("Precio: ").strip()
        
        try:
            precio = float(precio_input)
            if precio <= 0:
                print("precio debe ser mayor a 0.")
                continue
            break
        except ValueError:
            print("ingrese un numero valido.")
    
    # validar existencia
    while True:
        existencia_input = input("Cantidad en existencia: ").strip()
        
        try:
            existencia = int(existencia_input)
            if existencia < 0:
                print("no puede ser negativo.")
                continue
            break
        except ValueError:
            print("ingrese un numero entero.")
    
    # agregar producto
    nuevo_producto = {
        "codigo": codigo,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "existencia": existencia
    }
    
    productos.append(nuevo_producto)
    print(f"\nProducto '{nombre}' agregado correctamente.")
    return True

# 3.Buscar un producto por código
def buscar_producto(codigo):
    #Busca un producto por su código y devuelve sus datos
    for producto in productos:
        if producto["codigo"] == codigo:
            return producto
    return None


# 4.Actualizar el precio de un producto
def actualizar_precio(codigo):
    #Actualiza el precio de un producto existente
    producto = buscar_producto(codigo)
    
    if not producto:
        print(f"Producto con código {codigo} no encontrado.")
        return False
    
    print(f"\nProducto: {producto['nombre']}")
    print(f"Codigo: {producto['codigo']}")
    print(f"Categoria: {producto['categoria']}")
    print(f"Precio actual: {producto['precio']:.2f}")
    print(f"Existencia: {producto['existencia']} unidades")
    
    while True:
        try:
            nuevo_precio = float(input("\nNuevo precio: "))
            if nuevo_precio <= 0:
                print("precio debe ser mayor a 0.")
                continue
            break
        except ValueError:
            print("ingrese un numero valido.")
    
    producto["precio"] = nuevo_precio
    print(f"Precio actualizado a {nuevo_precio:.2f}")
    return True

# 5.Actualizar la existencia (inventario)
def actualizar_existencia(codigo):
    #Actualiza la cantidad en existencia de un producto
    producto = buscar_producto(codigo)
    
    if not producto:
        print(f"Producto con código {codigo} no encontrado.")
        return False
    
    print(f"\nProducto: {producto['nombre']}")
    print(f"Codigo: {producto['codigo']}")
    print(f"Categoria: {producto['categoria']}")
    print(f"Precio: {producto['precio']:.2f}")
    print(f"Existencia actual: {producto['existencia']} unidades")
    
    while True:
        try:
            nueva_existencia = int(input("\nNueva cantidad en existencia: "))
            if nueva_existencia < 0:
                print("no puede ser negativo.")
                continue
            break
        except ValueError:
            print("ingrese un numero entero.")
    
    producto["existencia"] = nueva_existencia
    print(f"Existencia actualizada a {nueva_existencia} unidades")
    return True

# 6.Eliminar un producto
def eliminar_producto(codigo):
    #Elimina un producto de la lista
    for i, producto in enumerate(productos):
        if producto["codigo"] == codigo:
            productos.pop(i)
            print(f"Producto '{producto['nombre']}' eliminado correctamente.")
            return True
    
    print(f"Producto con código {codigo} no encontrado.")
    return False

# 7.Obtener productos por categoría
def productos_por_categoria():
    #Muestra todas las categorías disponibles y los productos de la categoría seleccionada
    
    # Obtener categorías únicas
    categorias = []
    for producto in productos:
        if producto["categoria"] not in categorias:
            categorias.append(producto["categoria"])
    
    if len(categorias) == 0:
        print("No hay productos registrados.")
        return
    
    print("\n___ CATEGORÍAS DISPONIBLES ___")
    for i, cat in enumerate(categorias, 1):
        print(f"{i}. {cat}")
    
    print("\n___ SELECCIONE UNA CATEGORÍA ___")
    
    while True:
        try:
            opcion = int(input("Seleccione el número de la categoría: "))
            if opcion < 1 or opcion > len(categorias):
                print(f"Ingrese un número entre 1 y {len(categorias)}.")
                continue
            break
        except ValueError:
            print("Ingrese un número válido.")
    
    categoria_seleccionada = categorias[opcion - 1]
    
    productos_categoria = []
    for producto in productos:
        if producto["categoria"] == categoria_seleccionada:
            productos_categoria.append(producto)
    
    print(f"\n___ PRODUCTOS EN CATEGORÍA: {categoria_seleccionada.upper()} ___")
    for prod in productos_categoria:
        print(f"Código: {prod['codigo']}")
        print(f"Nombre: {prod['nombre']}")
        print(f"Precio: {prod['precio']:.2f}")
        print(f"Existencia: {prod['existencia']} unidades")
        print("-"*30)
    
    return productos_categoria

# 8.Producto más caro
def producto_mas_caro():
    #Encuentra y muestra el producto más caro
    if len(productos) == 0:
        print("No hay productos en el inventario.")
        return None
    
    mas_caro = productos[0]
    for producto in productos:
        if producto["precio"] > mas_caro["precio"]:
            mas_caro = producto
    
    print(f"\nProducto más caro:")
    print(f"{mas_caro['codigo']} - {mas_caro['nombre']} - {mas_caro['precio']:.2f}")
    return mas_caro


# 9.Producto más barato
def producto_mas_barato():
    #Encuentra y muestra el producto más barato
    if len(productos) == 0:
        print("No hay productos en el inventario.")
        return None
    
    mas_barato = productos[0]
    for producto in productos:
        if producto["precio"] < mas_barato["precio"]:
            mas_barato = producto
    
    print(f"\nProducto más barato:")
    print(f"{mas_barato['codigo']} - {mas_barato['nombre']} - {mas_barato['precio']:.2f}")
    return mas_barato
