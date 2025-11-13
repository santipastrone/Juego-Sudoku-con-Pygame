import random
import copy
import pygame
#1
def crear_matriz(filas:int, columnas:int, valor:any = None)->list:
    """Crea una matriz con un valor inicial.\n
    -Parametros:\n
    -filas(int): La cantidad de filas de la matriz.\n
    -columnas(int): La cantidad de columnas de la matriz.\n
    -Valor(Any): Tipo de valor que genera para la matriz.\n
    -Retorna::
    list: Una matriz con un tipo de dato.\n
    """
    matriz = []
    for _ in range(filas):
        fila = [valor] * columnas
        matriz += [fila]
    return matriz
#2
def validar_fila(matriz:list[list], valor:int, fila:int)->bool:
    """Verifica si un valor ya se encuentra en una fila específica de la matriz.\n
    -Parametros:\n
    -matriz(list[list]): La matriz a revisar.\n
    -valor(int): Valor a buscar en la fila.\n
    -fila(int): Indice de la fila a validar.\n
    -Retorna:\n
    bool: True si el valor no está presente en la fila, False si ya existe.\n"""
    resultado = True
    for i in range (len(matriz[fila])):
        if valor == matriz[fila][i]:
            resultado = False
            break
    return resultado
#3
def validar_columna(matriz:list[list], valor:int, columna:int)->bool:
    """Verifica si un valor ya se encuentra en una columna específica de la matriz.\n
    -Parametros:\n
    -matriz(list[list]):La matriz a revisar.\n
    -valor(int): Valor a buscar en la columna.\n
    -columna(int): Indice de la fila a validar.\n
    -Retorna:\n
    bool: True si el valor no está presente en la fila, False si ya existe.\n"""
    resultado = True
    for i in range(len(matriz)):
        if valor == matriz[i][columna]:
            resultado = False
            break
    return resultado
#4
def validar_submatriz(matriz:list[list], valor:int, fila:int, columna:int)->bool:
    """ Verifica si un valor ya se encuentra en la submatriz(3x3) correspondiente a una celda.\n
    -Parametros:\n
    -matriz(list[list]):La matriz a revisar.\n
    -valor(int): Valor a buscar en la submatriz.\n
    -fila(int): Fila de la celda objetivo.\n
    -columna(int): Columna de la celda objetivo.\n
    -Retorna:\n
    -bool: True si el valor no está presente en la submatriz, False si ya existe.\n"""
    resultado = True
    (fila_inicial_submatriz, columna_inicial_submatriz) = obtener_coordenada_superior_izquierda_submatriz(fila, columna)
    for i in range(fila_inicial_submatriz,fila_inicial_submatriz + 3):
        for j in range(columna_inicial_submatriz, columna_inicial_submatriz + 3):
            if matriz[i][j] == valor:
                resultado = False
    return resultado
#5
def obtener_coordenada_superior_izquierda_submatriz (fila_actual:int, columna_actual:int)->tuple:
    """Calcula la coordenada de la esquina superior izquierda de la submatriz 3x3 correspondiente a una celda.\n
    -Parametros:\n
    -fila_actual(int): Fila actual de la celda.\n
    -columna_actual(int): Columna actual de la celda.\n
    -Retorna:\n
    tuple: Coordenada (fila, columna) de la esquina superior izquierda de la submatriz.\n"""
    coordenada_fila = (fila_actual // 3) * 3
    coordenada_columna = (columna_actual // 3) * 3
    return (coordenada_fila, coordenada_columna)
#6
def es_valor_valido(valor:int, matriz:list, fila:int, columna:int)-> bool:
    """Valida si un valor puede ser colocado en una celda específica según las reglas del Sudoku.\n
    -Parametros:\n
    -valor(int): Valor a validar.\n
    -matriz(list): Matriz del Sudoku.\n
    -fila(int): Fila donde se quiere colocar un valor.\n
    -columna(int): Columna donde se quiere colocar el valor.\n
    -Retorna:\n
    bool:True si el valor es válido según fila, columna y submatriz y da False en caso de que ocurra lo contrario.\n"""
    return validar_fila(matriz, valor, fila) == True and validar_columna(matriz, valor, columna) == True and validar_submatriz(matriz, valor, fila, columna) == True
#7
def llenar_tablero(tablero:list[list])->bool:
    """Llena recursivamente un tablero de Sudoku con valores aleatorios válidos del 1 al 9.\n
    -Parametros:\n
    -tablero(list[list]): Tablero de sudoku a completar (9x9) con numeros aleatorios del 1 al 9 como valores.\n
    -Retorna:\n
    bool: True si se pudo llenar completamente el tablero, False si no fue posible.\n"""
    resultado = True
    for fila in range(9):  
        for col in range(9):  
            if tablero[fila][col] == 0: 
                usados = []    
                encontro = False      
                while len(usados) < 9 and encontro == False:   
                    num = random.randint(1, 9) 
                    repetido = False 
                    i = 0 
                    while i < len(usados): #Recorro la lista usados para ver si num ya está 
                        if usados[i] == num: 
                            repetido = True   
                        i += 1 
                    if repetido == False: #Sino se repetio
                        usados.append(num) #lo agrega a la lista de usados
                        if es_valor_valido(num, tablero, fila, col): #Valida el numero a colocar segun las reglas del sudoku
                            tablero[fila][col] = num 
                            if llenar_tablero(tablero): 
                                encontro = True 
                            else:
                                tablero[fila][col] = 0 
                if encontro == False:
                    resultado = False
                    break
        if resultado == False:
            break
    return resultado
#8
def crear_tablero()->list[list]:
    """Crea un tablero de Sudoku vacío (9x9) y lo llena con una solución válida.\n
    -Retorna:\n
    list[list]: Tablero de Sudoku completamente lleno.\n"""
    tablero = crear_matriz(9,9,0)
    llenar_tablero(tablero)
    return tablero
#9
def ocultar_celdas(tablero:list[list], dificultad:int)->list[list]:
    """Oculta celdas aleatorias en un tablero de Sudoku según el nivel de dificultad.\n
    -Parametros:\n
    -tablero(list[list]): Tablero de Sudoku completo.\n
    -dificultad(int): Cantidad de celdas que se desean ocultar segun la dificultad establecida.\n
    -Retorna:\n
    list[list]: Copia del tablero con las celdas ocultas (marcadas con 0).\n"""
    
    celdas_a_ocultar = dificultad 
    tablero_del_jugador = copy.deepcopy(tablero)
    while celdas_a_ocultar > 0:
        fila_aleatoria = random.randint(0,8)
        columna_aleatoria = random.randint(0,8)
        if tablero_del_jugador[fila_aleatoria][columna_aleatoria] != 0:
            tablero_del_jugador[fila_aleatoria][columna_aleatoria] = 0
            celdas_a_ocultar -= 1
    return tablero_del_jugador
#10
def crear_matriz_editable(tablero_jugador:list[list])->list[list]:
    """Crea una matriz booleana que indica qué celdas del tablero pueden ser modificadas por el jugador.\n
    -Parametros:\n
    -tablero_jugador(list[list]): Tablero con celdas ocultas (0) y visibles.\n
    -Retorna:\n
    list[list]: Matriz con True si la celda es editable, False si no lo es.\n"""
    matriz_editable = crear_matriz(9,9,0)
    for fila in range(len(tablero_jugador)): 
        for col in range(len(tablero_jugador[fila])): 
            if tablero_jugador[fila][col] != 0:
                matriz_editable[fila][col] = False #no queremos editarla
            else:
                matriz_editable[fila][col] = True #editable
    return matriz_editable
#11
def calcular_puntos(puntos_base:int, multiplicador_dificultad:int, cant_erroes:int, tiempo:int)->int:
    """Calcula el puntaje final del jugador teniendo en cuenta errores y tiempo transcurrido.\n
    -Parametros:\n
    -puntos_base(int): Puntaje inicial base.\n
    -multiplicador_dificultad(int): Multiplicador para calcular según dificultad.\n
    -cant_errores(int): Cantidad de errores cometidos.\n
    -tiempo(int): Tiempo de inicio del juego en milisegundos.\n
    -Retorna:\n
    int: Puntaje final calculado (no menor a 0)\n"""
    tiempo_actual = pygame.time.get_ticks() #el tiempo que esta pasando desde que se inicia el juego
    milisegundos_transcurridos = tiempo_actual - tiempo   #el tiempo final en lo que se termina el juego (lo que tardo en terminar)
    #descuentos por error
    porcentaje_perdida_por_error = 0.10
    porcentaje_perdida_tiempo = 0.10
    #descuentos por tiempo
    tiempo_penalizacion = 60000
    contador_perdida_tiempo = 0
    #para restar errores
    perdida_errores = puntos_base * (cant_erroes * porcentaje_perdida_por_error)
    #15/5 -> 3 (pasaron 5 min)
    #para restar por tiempo transcurrido
    contador_perdida_tiempo = milisegundos_transcurridos // tiempo_penalizacion
    perdida_por_tiempo = puntos_base * (contador_perdida_tiempo * porcentaje_perdida_tiempo) 
    
    puntaje_final = (puntos_base - perdida_por_tiempo - perdida_errores) * multiplicador_dificultad

    if puntaje_final < 0:
        puntaje_final = 0
    return int(puntaje_final)
#12
def verificar_estado_partida(tablero:list[list], tablero_jugador:list[list], cantidad_errores:int, limite_erorres_permitidos:int)->str:
    """Verifica el estado de la partida: continúa, gana o pierde.\n
    -Parametros:\n
    -tablero(list[list]): Tablero con la solución.\n
    -tablero_jugador(list[list]): Tablero actual del jugador.\n
    -cantidad_errores(int): Cantidad de errores cometidos.\n
    -limite_errores_permitidos(int): Límite de errores permitidos.\n
    -Retorna:\n
    str: retorna el estado de la partida como str "continua" "pierde" "gana".\n"""
    resultado = "continua"
    if cantidad_errores == limite_erorres_permitidos:
        resultado = "pierde"
    
    elif tablero == tablero_jugador:
        resultado = "gana"   
    return resultado
#13
def ingreso_posible(lista_opciones:list, valor_ingresado):
    """Verifica si un valor ingresado se encuentra dentro de una lista de opciones válidas.\n
    -Parametros:\n
    -lista_opciones(list): Lista con los valores válidos.\n
    -valor_ingresado: Valor que se desea verificar.\n
    -Retorna:\n
    bool: True si el valor está en la lista, False en caso contrario.\n"""
    resultado = False
    for i in range(len(lista_opciones)):
        if lista_opciones[i] == valor_ingresado:
            resultado = True
    return resultado
#14
def obtener_tiempo_formateado(tiempo_inicio:int)->tuple:
    """Calcula el tiempo transcurrido desde el inicio del juego y lo devuelve en minutos y segundos.\n
    -Parametros:\n
    -tiempo_inicio(int): Tiempo inicial en milisegundos.\n
    -Retorna:\n
    tuple: retorna el tiempo en forma de tupla (minutos, segundos).\n"""
    tiempo_actual = pygame.time.get_ticks()
    tiempo_transcurrido = tiempo_actual - tiempo_inicio
    segundos_totales = tiempo_transcurrido // 1000
    minutos = segundos_totales // 60
    segundos = segundos_totales % 60
    return (minutos, segundos)
