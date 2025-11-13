from generacion_sudoku import *
from pygame.locals import *
#1
def crear_botones(texto:str, x_porcentaje:float, y_porcentaje:float, ancho_porcentaje:float, alto_porcentaje:float, superficie:pygame.Surface, color:tuple=(0,0,0), width:int=3):
    """Crea un rectángulo con texto centrado en una posición relativa a la pantalla.\n
    -Parametros:\n
    -texto(str): Texto a mostrar dentro del rectángulo.\n
    -x_porcentaje(float): Porcentaje del ancho.\n
    -y_porcentaje(float): Porcentaje del alto.\n
    -ancho_porcentaje(float): Porcentaje del ancho del rectangulo.\n
    -alto_porcentaje(float): Porcentaje del alto del rectangulo.\n
    -superficie(pygame.Surface): Superficie donde se dibuja.\n
    -color(tuple): Color del rectangulo y texto.\n
    -width(int): Grosor del borde.\n
    -Retorna:\n
    pygame.Rect: El rectángulo creado.\n"""
    fuente = pygame.font.SysFont(None,30)
    ancho_ventana, alto_ventana = superficie.get_size()
    x = int(ancho_ventana * x_porcentaje)
    y = int(alto_ventana * y_porcentaje)
    ancho = int(ancho_ventana * ancho_porcentaje)
    alto = int(alto_ventana * alto_porcentaje)
    rectangulo = pygame.Rect(x, y, ancho, alto)
    pygame.draw.rect(superficie, color, rectangulo, width=width, border_radius=10)
    texto_fuente = fuente.render(texto, True, color)
    texto_boton = texto_fuente.get_rect(center=rectangulo.center)
    superficie.blit(texto_fuente, texto_boton)
    return rectangulo
#2
def crear_listado_botones(opciones:list, x_porcentaje:float, y_porcentaje:float, ancho_porcentaje:float, alto_porcentaje:float, superficie:pygame.Surface, separacion_botones:float, color:tuple=(0,0,0),tamaño_fuente=30)->list:
    """ Crea una lista de botones con opciones dadas y separación vertical entre ellos.\n
    -Parametros:\n
    -opciones(list): Lista de strings a usar como texto de los botones.\n
    -x_porcentaje(float): Porcentaje inicial desde X.\n
    -y_porcentaje(float): Porcentaje inicial desde Y.\n
    -ancho_porcentaje(float): Porcentaje del ancho de los botones.\n
    -alto_porcentaje(float): Porcentaje del alto de los botones.\n
    -superficie(pygame.Surface): Donde va a dibujar.\n
    -separacion_botones(float): Porcentaje de separacion de los botones.\n
    -color(tuple):  Color del botón y texto.\n
    -tamaño_fuente(int): Tamaño inicial de la fuente.\n
    -Retorna:\n
    list: Lista de los botones creados.\n"""
    lista_botones = []
    for i in range(len(opciones)):
        lista_botones.append(crear_botones(opciones[i], x_porcentaje, y_porcentaje, ancho_porcentaje, alto_porcentaje, superficie, color))
        y_porcentaje += separacion_botones
    return lista_botones
#3
def cambiar_texto(texto:str, boton:pygame.Rect, superficie:pygame.Surface, color=(0, 0, 0))->None:
    """ Cambia el texto que se muestra centrado dentro de un botón.\n
    -Parametros:\n
    -texto(str): Texto nuevo a mostrar.\n
    -boton(pygame.Rect): Botón donde centrar el texto.\n
    -superficie(pygame.Surface): Superficie donde dibujar.\n
    -color(tuple): Color del texto.\n
    -Retorna:\n
    -pygame.Rect: Rectángulo del texto cambiado.\n
    """
    fuente = pygame.font.SysFont(None, 36)
    texto_fuente = fuente.render(texto, True, color)
    texto_rect = texto_fuente.get_rect(center=boton.center)
    superficie.blit(texto_fuente, texto_rect)
    return texto_rect  
#4
def click_en_boton(evento:pygame.event, boton:pygame.Rect)->bool:
    """Detecta si hubo un click izquierdo dentro de un botón.\n
    -Parametros:\n
    -evento(pygame.Event): Evento actual.\n
    -boton(pygame.Rect): Boton a clickear.\n 
    -Retorna:\n
    bool: True si se clickeó dentro del botón, False si no.\n"""
    return evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1 and boton.collidepoint(evento.pos)
#5
def dibujar_tablero(sudoku:dict, superficie:pygame.Surface, porcentaje_x_inicial:float, porcentaje_y_inicial:float, porcentaje_ancho_tablero:float, porcentaje_alto_tablero:float, celda_seleccionada=None)->list[list]|None:
    """Dibuja el tablero de Sudoku en pantalla, incluyendo celdas, valores, errores y selección.
    -Parametros:
    -sudoku(dict): Contiene claves "jugador", "solucion", "editable", "rectangulos".
    -superficie(pygame.Surface): Superficie donde dibujar.
    -porcentaje_x_inicial(float): Porcentaje de X donde inicia a dibujar.
    -porcentaje_y_inicial(float): Porcentaje de Y donde inicia a dibujar.
    -porcentaje_ancho_tablero(float): Porcentaje del ancho del tablero.
    -porcentaje_alto_tablero(float): Porcentaje del alto del tablero.
    -celda_seleccionada(tuple): Celda actualmente seleccionada (parametro opcional).
    -Retorna:
    -list[list]: Matriz de rectángulos pygame.Rect para cada celda.
    """
    ancho_sup = superficie.get_width()
    alto_sup = superficie.get_height()

    coord_x_inicial = ancho_sup * porcentaje_x_inicial
    coord_y_inicial = alto_sup * porcentaje_y_inicial

    alto_tablero = alto_sup * porcentaje_alto_tablero
    ancho_tablero = ancho_sup * porcentaje_ancho_tablero
    
    celda_x = ancho_tablero / 9
    celda_y = alto_tablero / 9      
    
    fuente = pygame.font.SysFont(None, 36)

    valor_a_resaltar = None
    if celda_seleccionada:
        fila_sel, col_sel = celda_seleccionada
        valor = sudoku["jugador"][fila_sel][col_sel]
        if valor != 0:
            valor_a_resaltar = valor

    for i in range(9):
        coord_celda_y = coord_y_inicial + celda_y * i
        for j in range(9):
            coord_celda_x = coord_x_inicial + celda_x * j

            rectangulo_celda = pygame.Rect(coord_celda_x, coord_celda_y, celda_x, celda_y)
            if sudoku["rectangulos"][i][j] is None:
                sudoku["rectangulos"][i][j] = rectangulo_celda    

            if sudoku["jugador"][i][j] != sudoku["solucion"][i][j] and sudoku["editable"][i][j] and sudoku["jugador"][i][j] != 0:
                pygame.draw.rect(superficie, (255, 100, 100), rectangulo_celda) 
            elif celda_seleccionada == (i, j):
                pygame.draw.rect(superficie, (188, 127, 205), rectangulo_celda)  
            elif valor_a_resaltar is not None and sudoku["jugador"][i][j] == valor_a_resaltar:
                pygame.draw.rect(superficie,(205, 193, 255), rectangulo_celda)  
            else:
                pygame.draw.rect(superficie, (255, 255, 255), rectangulo_celda)  

            valor = sudoku["jugador"][i][j]
            if valor != 0:                
                texto = fuente.render(str(valor), True, (0, 0, 0))
                texto_rect = texto.get_rect(center=rectangulo_celda.center)
                superficie.blit(texto, texto_rect)

    for i in range(10):  
        grosor = 3 if i % 3 == 0 else 1
        
        y = coord_y_inicial + (i * celda_y) 
        x = coord_x_inicial + (i * celda_x)

        pygame.draw.line(superficie, (0, 0, 0), (coord_x_inicial, y), (coord_x_inicial + ancho_tablero, y), grosor)
        pygame.draw.line(superficie, (0, 0, 0), (x, coord_y_inicial), (x, coord_y_inicial + alto_tablero), grosor)

    return sudoku["rectangulos"]

#6
def dibujar_texto(texto:str, porcentaje_x:float, porcentaje_y:float, superficie:pygame.Surface, color=(0,0,0), tamaño_fuente=30)->None:
    """Dibuja texto centrado en una posición relativa a la pantalla.\n
    Parámetros:\n
    -texto(str): El texto a mostrar.\n
    -porcentaje_x(float): Posición horizontal.\n
    -porcentaje_y(float): Posición vertical.\n
    -superficie(pygame.Surface): La superficie donde dibujar.\n
    -color(tuple): Color del texto.\n
    -tamaño_fuente(int): Tamaño de la fuente.\n
    -Retorna:
    -none"""
    ancho_sup = superficie.get_width()
    alto_sup = superficie.get_height()

    tamaño_fuente = int(ancho_sup * 0.04) 
    fuente = pygame.font.SysFont(None, tamaño_fuente)
    render = fuente.render(texto, True, color)

    rectangulo_contenedor_texto = render.get_rect(center=(ancho_sup * porcentaje_x, alto_sup * porcentaje_y))
    superficie.blit(render, rectangulo_contenedor_texto)
#7
def obtener_volumen(volumen_texto:list, indice:int)->float:
    """Convierte un valor de volumen a decimal.\n
    -Parametros:\n
    -volumen_texto(list): Lista de valores de volumen.\n
    -indice(int): Posición del volumen a convertir.\n
    -Retorna:\n
    float: Volumen en formato decimal.\n"""
    return int(volumen_texto[indice]) / 100
#8
def click_en_celda(sudoku:dict, posicion_click:tuple)->tuple|None:
    """Verifica si se hizo clic en una celda editable del tablero.\n
    -Parametros:\n
    -sudoku(dict): Diccionario del tablero.\n
    -posicion_click(tuple): posicion x,y en forma de tupla (x,y).\n
    -Retorna:\n
    tuple: Coordenadas (fila, columna) de la celda clickeada, o None.\n"""
    celda_clickeada = None
    for fila in range(9):
        for col in range(9):
            celda = sudoku["rectangulos"][fila][col]
            if pygame.Rect.collidepoint(celda, posicion_click):
                celda_clickeada = (fila, col)
    return celda_clickeada
#9
def contenido_nombre_valido(nombre_usuario:str)->bool:
    """Verifica si un nombre de usuario solo contiene letras y números.\n
    -Parametros:\n
    -nombre_usuario(str): Nombre ingresado por el jugador.\n
    -Retorna:\n
    bool: True si es válido, False si contiene símbolos no permitidos.\n"""
    resultado = True
    for caracter in nombre_usuario:
        ascii = ord(caracter)
        numero = (ascii >= 48 and ascii <= 57)
        mayuscula = (ascii >= 65 and ascii <= 90)
        minuscula = (ascii >= 97 and ascii <= 122)
        if (numero == False and mayuscula == False and minuscula == False):
            resultado = False
    return resultado
#10
def mostrar_texto_separado(texto:list, x:float, y_inicial:float, separacion:float, superficie:pygame.Surface, color=(90,130,126), tamaño_fuente=20):
    """Dibuja una lista de líneas de texto separadas verticalmente.\n
    -Parametros:\n
    -texto(list): Lista de strings a mostrar.\n
    -x(float): Porcentaje horizontal del centro del texto.\n
    -y_inicial(float): Posición vertical inicial.\n
    -separacion(float): Distancia entre líneas.\n
    -superficie(pygame.Surface): Superficie donde dibujar.\n
    -color(tuple): Color del texto.\n
    -tamaño_fuente(int): Tamaño de la fuente.\n"""
    for i in range(len(texto)-1):
        y = y_inicial + i * separacion
        dibujar_texto(texto[i], x, y - 0.05, superficie, color, tamaño_fuente=tamaño_fuente)



