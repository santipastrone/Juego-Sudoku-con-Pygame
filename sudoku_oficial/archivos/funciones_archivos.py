import pygame
from generacion_sudoku import *
from time import *
#1
def inicializar_csv(ruta:str, encabezado:str):
    """Inicializa un archivo CSV si está vacío o no existe.\n
    -Parametros:\n
    -ruta(str): Ruta del archivo csv.\n
    -encabezado(str): El encabezado que escribe si el archivo no esta creado.\n
    """ 
    try:
        with open(ruta, "r") as archivo:
            contenido = archivo.read()
            if contenido == "":
                with open(ruta, "w") as archivo_escritura:
                    archivo_escritura.write(encabezado)
    except:
        with open(ruta, "w") as archivo: # crea el archivo si no existe
            archivo.write(encabezado)
#2
def leer_archivo(ruta:str)->str:
	with open(ruta, "r") as archivo:
			texto = archivo.read()
	return texto
#3
def agregar_linea(ruta:str, nombre:str, dificultad:str, puntos:int, tiempo:str):
    """Agrega una línea con los datos de un jugador al final del archivo CSV.\n
    -Parametros:\n
    -ruta(str): Ruta del archivo.\n
    -nombre(str): Nombre seleccionado por el jugador(dato).\n
    -dificultad(str): Dificultad seleccionada por el jugador(dato).\n
    -puntos(int): Puntos obtenidos al finalizar por el jugador(dato).\n
    -tiempo(str): Tiempo que tardo en finalizar el jugador(dato).\n
    """
    linea = f"{nombre},{dificultad},{puntos},{tiempo}\n"
    with open(ruta, "a") as archivo: # append
        archivo.write(linea)
#4
def borrar_lineas_vacias(lineas_texto:list)->list:
    """Elimina las líneas vacías al final de una lista de líneas de texto.\n
    -Parametros:\n
    -lineas_texto(list): Lista de líneas de texto.\n
    -Retorna:\n
    list: Lista sin líneas vacías al final.\n"""
    while len(lineas_texto) > 0 and lineas_texto[-1] == "":        
        lineas_texto = lineas_texto[:-1]
    return lineas_texto
#5
def parsear_csv_a_lista_de_diccionarios(ruta:str)->list[dict]:
    """Convierte un archivo CSV en una lista de diccionarios con los datos de cada jugador.\n
    -Parametros:\n
    ruta(str): Ruta del archivo csv.\n
    -Retorna:\n
    list[dict]: Lista de jugadores en formato diccionario.\n"""
    texto = leer_archivo(ruta)

    lineas_texto = texto.split("\n")
    lineas_texto = borrar_lineas_vacias(lineas_texto)

    encabezado = lineas_texto[0].split(",") 
    lista_diccionarios = []

    for linea_texto in lineas_texto[1:]: # salteo el encabezado
        datos_jugador = linea_texto.split(",") 
        diccionario = {}
        for i in range(len(encabezado)):
            diccionario[encabezado[i]] = datos_jugador[i]
        lista_diccionarios.append(diccionario)
    return lista_diccionarios
#6
def ordenar_leaderboard(lista_diccionario:list[dict])->list:
    """Ordena una lista de diccionarios por puntaje de forma descendente.\n
    -Parametros:\n
    -lista_diccionario(list[dict]): Lista de jugadores a ordenar.\n
    -Retorna:\n
    list: Retrona lista vacia en caso de no poder ordenar descendentemente los valores de la lista de diccionarios.\n"""
    if len(lista_diccionario) > 0:
        for i in range(len(lista_diccionario) - 1): 
            for j in range(i + 1, len(lista_diccionario)):
                if int(lista_diccionario[i]["puntos"]) < int(lista_diccionario[j]["puntos"]) : 
                    aux = lista_diccionario[j]
                    lista_diccionario[j] = lista_diccionario[i]
                    lista_diccionario[i] = aux
    else:
        return []
#7
def mostrar_leaderboard(lista_diccionario: list[dict], porcentaje_x_inicial:float, porcentaje_y_inicial:float, superficie:pygame.Surface, color=(0, 0, 0), porcentaje_alto_fila=0.08, porcentaje_ancho_columna=0.20):
    """Dibuja en pantalla el leaderboard ordenado con los mejores puntajes."""
    if len(lista_diccionario) > 0:
        ordenar_leaderboard(lista_diccionario)
        encabezados = ["TOP", "Nombre", "Dificultad", "Puntos", "Tiempo"]

        ancho_sup = superficie.get_width()
        alto_sup = superficie.get_height()

        x_inicial = ancho_sup * porcentaje_x_inicial
        y_inicial = alto_sup * porcentaje_y_inicial
        alto_fila = alto_sup * porcentaje_alto_fila

        ancho_columna_1 = ancho_sup * (porcentaje_ancho_columna * 0.5) 
        ancho_columna_otros = ancho_sup * porcentaje_ancho_columna      

        tamaño_fuente = int(alto_fila * 0.5)
        fuente = pygame.font.SysFont(None, tamaño_fuente)

        x_pos = x_inicial
        for i, texto_encabezado in enumerate(encabezados):
            ancho_col = ancho_columna_1 if i == 0 else ancho_columna_otros
            texto = fuente.render(texto_encabezado, True, color)
            superficie.blit(texto, (x_pos, y_inicial))
            x_pos += ancho_col

        rango = min(10, len(lista_diccionario))

        for i in range(rango):
            jugador = lista_diccionario[i]
            tiempo_total = int(jugador["tiempo"])
            minutos = tiempo_total // 60000
            segundos = (tiempo_total // 1000) % 60
            tiempo_formateado = f"{minutos:02d}:{segundos:02d}"
            valores = [str(i + 1), jugador["nombre"], jugador["dificultad"], jugador["puntos"], tiempo_formateado]

            x_pos = x_inicial
            for j, valor in enumerate(valores):
                ancho_col = ancho_columna_1 if j == 0 else ancho_columna_otros
                texto = fuente.render(str(valor), True, color)
                superficie.blit(texto, (x_pos, y_inicial + (i + 1) * alto_fila))
                x_pos += ancho_col

#8
def es_usuario_repetido(nombre_usuario:str, lista_leaderboard:list[dict])->bool:
    """Verifica si un usuario ya está registrado en el leaderboard.\n
    -Parametros:\n
    -nombre_usuario(str): Nombre ingresado por el jugador.\n
    -lista_leaderboard(list[list]): Lista de la leaderboard a comparar.\n
    -Retorna:\n
    bool: True si ya existe, False si no.\n"""
    resultado = False
    for i in range(len(lista_leaderboard)):
        if lista_leaderboard[i]["nombre"] == nombre_usuario:
            resultado = True
    return resultado
#9
def mejor_puntuacion_personal(ruta:str, nombre_usuario:str, puntaje_final:int, duracion_total_partida:str, dificultad:str, lista_leaderboard:list[list])->bool:
    """Actualiza el leaderboard si el jugador supera su mejor puntaje personal.\n
    -Parametros:\n
    -ruta(str): Ruta del archivo CSV.\n
    -nombre_usuario(str): Nombre del jugador.\n
    -puntaje_final(int): Puntaje conseguido en la partida actual.\n
    -duracion_total_partida(str): Duración de la partida.\n
    -dificultad(str): Nivel de dificultad.\n
    -lista_leaderboard(list[list]): Lista con los registros actuales.\n
    -Retorna:\n
    bool: True si se actualizó el puntaje, False en caso contrario.\n"""
    resultado = False
    for i in range(len(lista_leaderboard)):
        if nombre_usuario == lista_leaderboard[i]["nombre"]:
            if int(lista_leaderboard[i]["puntos"]) < puntaje_final:
                lista_leaderboard[i]["dificultad"] = dificultad
                lista_leaderboard[i]["puntos"] = puntaje_final
                lista_leaderboard[i]["tiempo"] = duracion_total_partida
                actualizar_csv(ruta, lista_leaderboard)
                resultado = True
                break
    return resultado
#10
def actualizar_csv(ruta:str, lista_diccionarios:list[list])->None:
    """Actualiza un archivo CSV con la información contenida en una lista de diccionarios.\n
    -Parametros:\n
    -ruta(str): Ruta del archivo CSV.\n
    -lista_diccionarios(list[list]): Datos a guardar en el archivo.\n
    -Retorna:\n
    None.\n"""
    with open(ruta, "w") as archivo:
        archivo.write("nombre,dificultad,puntos,tiempo\n")
        for jugador in lista_diccionarios:
            linea = f"{jugador['nombre']},{jugador['dificultad']},{jugador['puntos']},{jugador['tiempo']}\n"
            archivo.write(linea)