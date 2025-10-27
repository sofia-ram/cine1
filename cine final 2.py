# Sistema de Reserva de Asientos de Cine

# Diccionario de películas disponibles y sus funciones (horarios)
# Cada función tiene una matriz de asientos independiente.
peliculas = {
    "1": {
        "titulo": "🕰️ Alicia a través del espejo",
        "genero": "Fantasia",
        "duracion": "113 min",
        "edad": "9 años",
        "funciones": {
            "a": {"horario": "2:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "b": {"horario": "5:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "c": {"horario": "9:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]}
        }
    },
    "2": {
        "titulo": "👰‍♀️ El cadáver de la novia",
        "genero": "Romance",
        "duracion": "76 min",
        "edad": "12 años",
        "funciones": {
            "a": {"horario": "3:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "b": {"horario": "6:45 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "c": {"horario": "10:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]}
        }
    },
    "3": {
        "titulo": "🪄 Harry Potter",
        "genero": "Ciencia Ficción",
        "duracion": "152 min",
        "edad": "7 años",
        "funciones": {
            "a": {"horario": "1:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "b": {"horario": "4:45 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "c": {"horario": "8:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]}
        }
    },
    "4": {
        "titulo": "🪡 Coraline",
        "genero": "Aventura",
        "duracion": "100 min",
        "edad": "7 años",
        "funciones": {
            "a": {"horario": "3:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "b": {"horario": "7:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "c": {"horario": "10:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]}
        }
    },
    "5": {
        "titulo": "🐉 El viaje de Chihiro",
        "genero": "Aventura",
        "duracion": "125 min",
        "edad": "7 años",
        "funciones": {
            "a": {"horario": "2:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "b": {"horario": "6:00 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]},
            "c": {"horario": "9:30 pm", "asientos": [["." for _ in range(15)] for _ in range(10)]}
        }
    }
}

# variables
letras = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O"]
reservas = []  # Lista para guardar las reservas

# Funciones
def menu_cine():
    print(" ============================")
    print("||----------- CINE -------- ||")
    print(" ============================")
    print("[1] Cartelera.")
    print("[2] Reservar asiento.")
    print("[3] Ver asientos disponibles.")
    print("[4] Ver mis reservas.")
    print("[5] Salir.")

def respuesta_usuario():
    while True:
        try:
            opcion = int(input("Por favor elige una opcion (1-5): "))
            if opcion >= 1 and opcion <= 5:
                return opcion
            else:
                print("Ingrese un valor valido: ")
        except ValueError:
            print("Error, intente nuevamente.")

def mostrar_peliculas():
    """Muestra el catálogo de películas disponibles y sus horarios/funciones"""
    print("\n" + "="*70)
    print("                      PELÍCULAS DISPONIBLES")
    print("="*70)
    for id_pelicula, info in peliculas.items():
        print(f"--- {id_pelicula}. {info['titulo']} ---")
        print(f"   Género: {info['genero']} | Duración: {info['duracion']} | Edad: {info['edad']}")
        print("   Horarios Disponibles:")
        for id_funcion, funcion_info in info['funciones'].items():
            print(f"     [{id_funcion}] - {funcion_info['horario']}")
        print("-" * 70)

def asientos_u(asientos):
    """Muestra la matriz de asientos para una función específica, con el encabezado alineado."""
    cont = 1
    
    # 1. Imprimir encabezado de columnas (Letras)
    # Espacios iniciales: 3 espacios para compensar el número de fila (2 caracteres) y el separador '|' (1 carácter)
    print(" " * 3, end="")
    
    # Imprimir cada letra con un espaciado de 5 caracteres para alinearse con ' [.] ' (columnas)
    for letra in letras:
        # {letra:^3} centra la letra en un campo de 3 caracteres. Los espacios a los lados lo completan.
        print(f" {letra:^3} ", end="") 
        
    # Línea separadora. Hay 15 columnas de 5 caracteres
    print("\n" + " " * 3 + "-" * (len(letras) * 5)) 
    
    # 2. Imprimir filas (Números) y estado de asientos
    for fila in asientos:
        print(f"{cont:2}", end="|") # Número de fila (2 caracteres) y separador '|' (1 carácter)
        cont += 1
        for columna in fila:
            # Imprime cada asiento como 5 caracteres: ' [.] '
            print(f" [{columna}] ", end ="") 

        print("")
    print("")

def preguntar_fila():
    """Pide y valida la fila del asiento (1-10)"""
    while True:
        try:
            fila = int(input("Selecciona la fila (1-10): "))
            if 1 <= fila <= 10:
                return fila
            else:
                print("Error, por favor seleccione de (1-10): ")
        except ValueError:
            print("Error, intente nuevamente.")

def obtener_columna():
    """
    Pide y valida la columna del asiento (A-O).
    Se convierte a mayúsculas inmediatamente para ser acotada por esa parte.
    """
    while True:
        columna_letra = input("Seleccione la columna (A-O): ").upper()
        if columna_letra in letras:
            return letras.index(columna_letra)
        
        print("Error, seleccione desde la (A-O)")

def reservar_asiento():
    """Gestiona la reserva de asiento completa, incluyendo selección de película y función"""
    print("\n" + "="*50)
    print("          RESERVAR ASIENTO")
    print("="*50)
    
    # 1. Seleccionar película
    mostrar_peliculas()
    
    while True:
        id_pelicula = input("\nSeleccione el número de la película (1-5): ")
        if id_pelicula in peliculas:
            pelicula_seleccionada = peliculas[id_pelicula]
            break
        else:
            print("Película no válida. Intente nuevamente.")
    
    # 2. Seleccionar función/horario
    print(f"\nPelícula: {pelicula_seleccionada['titulo']}")
    funciones_disp = pelicula_seleccionada['funciones']
    print("Horarios disponibles:")
    for id_funcion, info in funciones_disp.items():
        print(f"  [{id_funcion}] - {info['horario']}")

    while True:
        id_funcion = input("Seleccione la letra del horario/función: ").lower()
        if id_funcion in funciones_disp:
            funcion_seleccionada = funciones_disp[id_funcion]
            break
        else:
            print("Opción de horario no válida. Intente nuevamente.")
            
    
    asientos_funcion = funcion_seleccionada['asientos']
    horario_seleccionado = funcion_seleccionada['horario']
    
    # 3. Seleccionar asiento 
    print(f"\nFunción seleccionada: {pelicula_seleccionada['titulo']} a las {horario_seleccionado}")
    asientos_u(asientos_funcion) 
    
    while True:
        fila = preguntar_fila() - 1 # Se resta 1 para el índice de la lista (0-9)
        columna = obtener_columna() # Ya devuelve el índice (0-14)
        
        if asientos_funcion[fila][columna] == "X":
            print("="*50)
            print("El asiento seleccionado ya está reservado (X). Vuelve a elegir otro.")
            print("="*50)
        else:
            # Reservar asiento
            asientos_funcion[fila][columna] = "X"
            letra_columna = letras[columna]
            numero_fila = fila + 1
            asiento = f"{numero_fila}{letra_columna}"
            
            # Agregar a reservas
            reserva = {
                "pelicula": pelicula_seleccionada['titulo'],
                "horario": horario_seleccionado,
                "asiento": asiento
            }
            reservas.append(reserva)
            
            print("\n" + "="*50)
            print("✓ RESERVA EXITOSA")
            print("="*50)
            print(f"🎬 Película: {pelicula_seleccionada['titulo']}")
            print(f"🕒 Horario: {horario_seleccionado}")
            print(f"💺 Asiento: {asiento}")
            print("\n¡Disfruta tu película! 🍿")
            print("="*50)
            
            input("\nPresione una tecla para continuar...")
            break

def ver_asientos_disponibles():
    """Permite al usuario ver el estado de asientos de una función específica"""
    print("\n" + "="*50)
    print("     VER ESTADO DE ASIENTOS")
    print("="*50)

    # Este ya seria un procesoo es similar a la reserva, pero solo se muestra la matriz.
    mostrar_peliculas()
    
    while True:
        id_pelicula = input("\nSeleccione el número de la película (1-5): ")
        if id_pelicula in peliculas:
            pelicula_seleccionada = peliculas[id_pelicula]
            break
        else:
            print("Película no válida. Intente nuevamente.")
    
    print(f"\nPelícula: {pelicula_seleccionada['titulo']}")
    funciones_disp = pelicula_seleccionada['funciones']
    print("Horarios disponibles:")
    for id_funcion, info in funciones_disp.items():
        print(f"  [{id_funcion}] - {info['horario']}")

    while True:
        id_funcion = input("Seleccione la letra del horario/función: ").lower()
        if id_funcion in funciones_disp:
            funcion_seleccionada = funciones_disp[id_funcion]
            break
        else:
            print("Opción de horario no válida. Intente nuevamente.")

    asientos_funcion = funcion_seleccionada['asientos']
    horario_seleccionado = funcion_seleccionada['horario']

    print(f"\nESTADO DE ASIENTOS para: {pelicula_seleccionada['titulo']} a las {horario_seleccionado} (X = Reservado, . = Libre)")
    asientos_u(asientos_funcion)

    input("\nPresione una tecla para continuar -->")

def ver_reservas():
    """Muestra todas las reservas realizadas"""
    print("\n" + "="*50)
    print("           MIS RESERVAS")
    print("="*50)
    
    if not reservas:
        print("📝 No tienes reservas realizadas")
        input("Presione una tecla para continuar...")
        return
    
    for i, reserva in enumerate(reservas, 1):
        print(f"{i}. 🎬 {reserva['pelicula']}")
        print(f"   🕒 Horario: {reserva['horario']}")
        print(f"   💺 Asiento: {reserva['asiento']}")
        print("   " + "-" * 40)
    
    print(f"\nTotal de reservas: {len(reservas)}")
    input("\nPresione una tecla para continuar...")

# Menú principal
while True:
    menu_cine()
    opc = respuesta_usuario()
    if opc == 1:
        mostrar_peliculas()
        input("Presione una tecla para continuar --> ")
    elif opc == 2:
        reservar_asiento()
    elif opc == 3:
        ver_asientos_disponibles()
    elif opc == 4:
        ver_reservas()
    elif opc == 5:
        print("¡Gracias por usar nuestro sistema de reservas! 🎬")
        break