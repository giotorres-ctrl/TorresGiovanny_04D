#Tienda de Videojuegos GameHub
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}

def leer_opciones():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except:
            print("Debe seleccionar una opcion valida")
            
def validar_codigo(codigo, juegos):
    codigo = codigo.strip().upper()
    
    if codigo == "":
        return False
    
    return codigo not in juegos

def validar_titulo(titulo):
    return titulo.strip() != ""

def validar_plataforma(plataforma):
    return plataforma.strip() != ""

def validar_genero(genero):
    return genero.strip() != ""

def validar_clasificacion(clasificacion):
    clasificacion = clasificacion.upper()
    return clasificacion in ["E", "T", "M"]

def validar_multiplayer(valor):
    valor = valor.lower()
    return valor == "s" or valor == "n"

def validar_editor(editor):
    return editor.strip() != ""

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock > 0

def buscar_codigo(codigo, inventario):
    codigo = codigo.upper()
    
    for clave in inventario:
        if clave.upper() == codigo:
            return True
        
    return False

#opcion 1
def stock_plataforma(plataforma, juegos, inventario):
    total = 0
    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]
    print("El total de stock disponible es:", total)

#opcion 2
def busqueda_precio(p_min, p_max, juegos, inventario):
    encontrados = []
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            encontrados.append(titulo + "--" + codigo)
    encontrados.sort()
    if len(encontrados) == 0:
        print("No hay juegos en ese rango de precio.")
    else:
        print("Los juegos encontrados son", encontrados)
        
#opcion 3        
def actualizar_precio(codigo, nuevo_precio, inventario):
    codigo = codigo.upper()
    if buscar_codigo(codigo, inventario):
        inventario[codigo][0] = nuevo_precio
        print("Precio actualizado!!")
    else:
        print("El codigo no existe.")
        
#opcion 4
def agregar_juego(juegos, inventario):
    while True:
        codigo = input("Codigo:").upper()
        if validar_codigo(codigo, juegos):
            break
        else:
            print("Codigo invalido o ya existe.")
    while True:
        titulo = input("Titulo: ")
        if validar_titulo(titulo):
            break
        else:
            print("Titulo invalido.")
    while True:
        plataforma = input("Plataforma: ")
        if validar_plataforma(plataforma):
            break
        else:
            print("Plataforma invalida.")
    while True:
        genero = input("Genero: ")
        if validar_genero(genero):
            break
        else:
            print("Genero invalido.")
    while True:
        clasificacion = input("Clasificacion (E/T/M): ").upper()
        if validar_clasificacion(clasificacion):
            break
        else:
            print("Clasificacion invalida.")
    while True:
        multiplayer = input("¿Tiene multijugador? (S/N): ").lower()
        if validar_multiplayer(multiplayer):
            if multiplayer == "s":
                multiplayer = True
            else:
                multiplayer = False
            break
        else:
            print("Debe ingresar S o N.")
    while True:
        editor = input("Editor: ")
        if validar_editor(editor):
            break
        else:
            print("Editor invalido.")
    while True:
        try:
            precio = int(input("Precio: "))
            if validar_precio(precio):
                break
            print("Precio invalido")
        except:
            print("Debe ingresar un numero.")
    while True:
        try:
            stock = int(input("Stock: "))
            if validar_stock(stock):
                break
            print("Stock invalido.")
        except:
            print("Debe ingresar un numero.")
    
    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion,
        multiplayer,
        editor
    ]
    inventario[codigo] = [precio, stock]
    print("Juego agregado correctamente.")
    
#opcion 5
def eliminar_juego(codigo, juegos, inventario):
    codigo = codigo.upper()
    if buscar_codigo(codigo, inventario):
        del juegos[codigo]
        del inventario[codigo]
        print("Juego eliminado.")
    else:
        print("Codigo no existe.")
        
#Menu Principal
while True:
    print("\n===== GameHub =====")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    
    opcion = leer_opciones()
    if opcion == 1:
        plataforma = input("Ingrese plataforma: ")
        stock_plataforma(plataforma, juegos, inventario)
    
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Precio minimo: "))
                p_max = int(input("Precio maximo: "))
                if p_min <= p_max:
                    break
                else:
                    print("El precio minimo no puede ser mayor al maximo.")
            except:
                print("Debe ingresar valores numericos.")
        busqueda_precio(p_min, p_max, juegos, inventario)
    
    elif opcion == 3:
        codigo = input("ingrese codigo: ").upper()
        if buscar_codigo(codigo, inventario):
            while True:
                try:
                    nuevo_precio = int(input("Nuevo precio: "))
                    if validar_precio(nuevo_precio):
                        break
                    else:
                        print("Precio invalido.")
                except:
                    print("Debe ingresar un numero.")
            actualizar_precio(codigo, nuevo_precio, inventario)
        else:
            print("El codigo no existe.")
    
    elif opcion == 4:
        agregar_juego(juegos, inventario)
    
    elif opcion == 5:
        codigo = input("Ingrese codigo a eliminar: ").upper()
        eliminar_juego(codigo, juegos, inventario)
    else:
        print("Programa finalizado")
        break
        