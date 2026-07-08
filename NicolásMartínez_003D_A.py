def menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Stock por plataforma
2. Búsqueda de juegos por rango de precio
3. Actualizar precio de juego
4. Agregar juego
5. Eliminar juego
6. Salir
=====================================""")
    op = input("Ingrese su opción: ")
    return op

# Opción 1 — Stock por plataforma

def stock_plataforma(plataforma):
    contador = 0
    plataforma = input("Ingrese la plataforma que desea buscar: ")
    for juegos in inventario.values():
        if inventario == plataforma[0].lower():
            contador += 1
    if contador != 0:
        print(f"Total de stock disponible {juegos}")

# Opción 2 — Búsqueda de juegos por rango de precio

def busqueda_precio(p_min, p_max): # QUite validarNro
    encontrado = False
    p_min = validarNro(int, "Ingrese precio minimo: ", "El precio debe ser mayor a 0", "Debe ingresar valores enteros", 1)
    p_max = validarNro(int, "Ingrese precio maximo: ", "El precio debe ser mayor", +str(p_min), "Precio es un numero", p_min)
    for valor in inventario.items():
        if valor[0] >= p_min and valor[0] <= p_max:
            print(f"Valor  del juego {inventario} es de {valor} ")
            encontrado = True
    if not encontrado:
        print("No se encontro juegos en el rango de precio")

# Opción 3 — Actualizar precio de juego

def actualizar_precio(codigo, nuevo_precio, miInv, validarNro):
    noExiste = True
    opcion = validarNro(int, "¿Desea actualizar otro precio (s/n)?: ",
                        "opcion, no existe",
                        "opcion es un numero",
                        1,2)
    while noExiste:
        codigo = input("Ingrese el codigo: ").upper()
        if codigo in miInv:
            noExiste = False
        else:
            print("Codigo de juego no existe")
    if opcion == "s":
        nuevo_precio = validarNro(int,
                               "Ingrese nuevo precio: ",
                               "Precio debe ser mayor a 0",
                               "Precio es un numero",
                               1)
        miInv[codigo][0] = nuevo_precio
        print("Precio actualizado")
    else:
        print("Volviendo al menú")  
    return inventario

def validarNro(tipo, txtint, txtError, txtExcep, vmin=None, vmax=None):
    repite = True
    while repite:
        try:
            nro = tipo(input(txtint))
            if vmin != None and vmax != None:
                if nro >= vmin and nro <= vmax:
                    repite = False
                else:
                    print(txtError)
            elif vmin != None:
                if vmin <= nro:
                    repite = False
                else:
                    print(txtError)
            elif vmax != None:
                if vmax >= nro:
                    repite = False
                else:
                    print(txtError)
            else:
                repite = False
        except:
            print(txtExcep)
    return nro

# Opción 4 — Agregar juego

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    
    codigo 
    titulo 
    plataforma
    genero
    clasificacion 
    multiplayer
    editor
    precio
    stock

# Opción 5 - Eliminar juego

def eliminar_juego(codigo):
    codigo = ("Ingrese el codigo del videojuego que desea eliminar")
    codigoEncontrado = True
    if codigo == juegos and codigo == inventario:
        juegos.pop[codigo]
        inventario.pop[codigo]
        print("Operacion exitosa")
        return codigo
    else:
        print("El codigo no existe")
        codigoNoEncontrado = False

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

opc = ""

while opc != "6":
    opc = menu()
    if opc == "1":
        stock_plataforma(juegos)
    elif opc == "2":
        busqueda_precio(juegos)
    elif opc == "3":
        actualizar_precio(inventario, juegos)
    elif opc == "4":
        agregar_juego
    elif opc == "5":
        eliminar_juego(inventario, juegos)
    elif opc == "6":
        print("Programa finalizado")
    else:
        print("Error opción no existe")