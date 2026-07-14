juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

def stock_plataforma(plataforma):
    total_stock = 0
    plataforma_norm = plataforma.strip().lower()
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma_norm:
            if codigo in inventario:
                total_stock += inventario[codigo][1]

    print(f"El total de stock disponible para {plataforma.strip()} es: {total_stock}")
def busqueda_precio(p_min, p_max):
    resultados = []
    
    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos.get(codigo, ["<Título desconocido>"])[0]
            resultados.append(f"{titulo}--{codigo}")
    
    if len(resultados) > 0:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios")

def actualizar_precio(codigo, nuevo_precio):
    codigo_upper = codigo.strip().upper()
    if nuevo_precio <= 0:
        return False, "El precio debe ser mayor a cero"
    if codigo_upper not in inventario:
        return False, "El codigo no existe"
    inventario[codigo_upper][0] = nuevo_precio
    return True, "Precio actualizado"
def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if codigo.upper() in juegos:
        return False
    return True

def validar_texto(texto):
    return texto.strip() != ""

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ['s', 'n']

def validar_precio(precio):
    return precio > 0

def validar_stock(stock):
    return stock >= 0

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    codigo_upper = codigo.upper()
    if codigo_upper in juegos:
        return False
    
    mp_bool = True if multiplayer.lower() == 's' else False
    juegos[codigo_upper] = [titulo, plataforma, genero, clasificacion.upper(), mp_bool, editor]
    inventario[codigo_upper] = [precio, stock]
    return True
def eliminar_juego(codigo):
    codigo_upper = codigo.upper()
    if codigo_upper in juegos and codigo_upper in inventario:
        del juegos[codigo_upper]
        del inventario[codigo_upper]
        return True
    return False

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    
    opcion = input("Ingrese opción: ")

    if opcion == '1':
        plat = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plat)
        
    elif opcion == '2':
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("El precio mínimo debe ser menor o igual al máximo y ambos mayores o iguales a cero.")
            except ValueError:
                print("Debe ingresar valores enteros")
                
    elif opcion == '3':
        while True:
            cod = input("Ingrese código del juego: ")
            
            try:
                n_precio = int(input("Ingrese nuevo precio: "))
            except ValueError:
                print("Debe ingresar un número entero válido")
                continue
                
            exito, mensaje = actualizar_precio(cod, n_precio)
            print(mensaje)
                
            resp = input("¿Desea actualizar otro precio (s/n)?: ").lower()
            if resp != 's':
                break
                
    elif opcion == '4':
        agregar_ok = False
        while not agregar_ok:
            while True:
                cod = input("Ingrese código del juego: ")
                valido, msg = validar_codigo(cod)
                if valido:
                    break
                print("Error: " + msg)
            
            while True:
                tit = input("Ingrese título: ")
                if validar_texto(tit):
                    break
                print("Error: El título no puede estar vacío")
            
            while True:
                plat = input("Ingrese plataforma: ")
                if validar_texto(plat):
                    break
                print("Error: La plataforma no puede estar vacía")
            
            while True:
                gen = input("Ingrese género: ")
                if validar_texto(gen):
                    break
                print("Error: El género no puede estar vacío")
            
            while True:
                clas = input("Ingrese clasificación (E, T, M): ")
                if validar_clasificacion(clas):
                    break
                print("Error: Clasificación debe ser E, T o M")
            
            while True:
                mult = input("¿Es multiplayer? (s/n): ")
                if validar_multiplayer(mult):
                    break
                print("Error: Debe ingresar 's' o 'n'")
            
            while True:
                edit = input("Ingrese editor: ")
                if validar_texto(edit):
                    break
                print("Error: El editor no puede estar vacío")
            
            while True:
                try:
                    prec = int(input("Ingrese precio: "))
                    if validar_precio(prec):
                        break
                    print("Error: El precio debe ser mayor que cero")
                except ValueError:
                    print("Error: Debe ingresar un número entero para el precio")
            
            while True:
                try:
                    stk = int(input("Ingrese stock: "))
                    if validar_stock(stk):
                        break
                    print("Error: El stock debe ser un número entero mayor o igual a cero")
                except ValueError:
                    print("Error: Debe ingresar un número entero para el stock")
            
            if agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk):
                print("Juego agregado exitosamente")
                agregar_ok = True
            else:
                print("Error: No se pudo agregar el juego")

    elif opcion == '5':
        cod = input("Ingrese código del juego que desea eliminar: ")
        if eliminar_juego(cod):
            print("Juego eliminado")
        else:
            print("El código no existe")
            
    elif opcion == '6':
        print("Programa finalizado")
        break
        
    else:
        print("Debe seleccionar una opción válida")