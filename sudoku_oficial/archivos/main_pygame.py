from funciones_estetica import *
from generacion_sudoku import *
from funciones_archivos import *
from time import *
import pygame 
pygame.init()
blanco = (255, 255, 255)
fuente = pygame.font.SysFont(None, 36)

# CSV iniciales
ruta_leaderboard = "leaderboard.csv"
encabezado = "nombre,dificultad,puntos,tiempo\n"
lista_leaderboard = []

#variables iniciales
ingresos_posibles = ["1","2","3","4","5","6","7","8","9"]
puntos_base = 10000
click_procesado = False
partida_iniciada = False
celda_seleccionada = None
sudoku = None
contador_errores = 0
limite_errores = 3
estado_partida = "continua"
puede_escribir = True
puntaje_registrado = False
mensaje_advertencia = ""
nickname_aprobado = False
puntaje_final = 0
duracion_total_partida = 0
leaderboard_creado = False
tiempo_fin_partida = 0  
nombre_usuario = ""

#configuraciones default valores
configuraciones = ["Resolucion", "Dificultad", "Volumen", "Volver"]

resoluciones_texto = ["500x400", "900x700", "1200x900"]
resoluciones_valores = [(500,400), (900,700), (1200, 900)]

dificultades_texto = ["Facil", "Intermedio", "Dificil"]
dificultades_multiplicador = [1,2,3]
dificultades_celdas_ocultas = [1, 33, 49] 

volumen_texto = ["0", "10", "20", "30", "40", "50", "60", "70", "80", "90", "100"]

incrementos = [">", ">", "+"]
decrementos = ["<", "<", "-"]

#configuraciones default INDICES DE LISTAS
indice_resolucion = 1
indice_dificultad = 0
indice_volumen = 2

pantalla = pygame.display.set_mode(resoluciones_valores[indice_resolucion])
pygame.display.set_caption("Sudoku")
pygame.display.set_icon(pygame.image.load("archivos/icono.jpg"))


FPS = 60
clock = pygame.time.Clock()

#banderas pantallas
pantalla_actual = "Menu"

# config volumen
pygame.mixer.init()

#pygame.mixer.music.load('archivos\Papas Pizzeria - Intro.mp3')
#pygame.mixer.music.set_volume(obtener_volumen(volumen_texto, indice_volumen))
#pygame.mixer.music.play(-1)
click_sound = pygame.mixer.Sound("archivos\Button Click - Sound Effect (mp3cut.net).mp3")
fondo_menu = pygame.image.load("archivos/fondo_menu.png")
fondo_menu = pygame.transform.scale(fondo_menu, pantalla.get_size())
fondo_sudoku = pygame.image.load("archivos/fondo_partida.jpg")
fondo_sudoku = pygame.transform.scale(fondo_sudoku, pantalla.get_size())
fondo_config = pygame.image.load("archivos\configuracion_fondo.jpg")
fondo_config = pygame.transform.scale(fondo_config, pantalla.get_size())
fondo_leaderboard = pygame.image.load("archivos/fondo_leaderboardd.jpg")
musica_puntaje_reproducida = False
musica_menu_reproducida = False
while True:
        clock.tick(FPS)
        if pantalla_actual == "Menu":
            if musica_menu_reproducida == False:
                pygame.mixer.music.stop()  
                pygame.mixer.music.load('archivos/Papas Pizzeria - Intro.mp3')
                pygame.mixer.music.set_volume(obtener_volumen(volumen_texto, indice_volumen))
                pygame.mixer.music.play(-1)
                musica_menu_reproducida = True
                musica_puntaje_reproducida = False
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                pantalla.fill(blanco)
                pantalla.blit(fondo_menu, (0, 0))
                opciones = ["Jugar", "Puntaje", "Configuracion", "Salir"]
                botones_opciones_inicio = crear_listado_botones(opciones, 0.3, 0.43, 0.4, 0.1, pantalla, 0.13,(255, 245, 228))
                titulo_configuracion = crear_botones("SUDOKU", 0.21, 0.10, 0.6, 0.2, pantalla,(255, 245, 228))
                desarrolladores_texto = dibujar_texto("SS", 0.03, 0.98,pantalla,(255, 245, 228),tamaño_fuente=1)
                version_texto = dibujar_texto("V5.7.2", 0.93, 0.98,pantalla,(255, 245, 228),tamaño_fuente=1)
                if click_en_boton(evento, botones_opciones_inicio[0]):
                    pantalla_actual = "Jugar"
                if click_en_boton(evento, botones_opciones_inicio[1]):
                    pantalla_actual = "Puntaje"
                if click_en_boton(evento, botones_opciones_inicio[2]):
                        pantalla_actual = "Configuracion"
                if click_en_boton(evento, botones_opciones_inicio[3]):
                        pygame.quit()
                        quit()            

        elif pantalla_actual == "Configuracion":
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    quit()

            pantalla.fill(blanco)
            pantalla.blit(fondo_config, (0, 0))
            titulo_configuracion = crear_botones("CONFIGURACION", 0.21, 0.02, 0.6, 0.2, pantalla,(255, 225, 255))

            texto_indice_resolucion = crear_botones(resoluciones_texto[indice_resolucion], 0.3, 0.43, 0.4, 0.1, pantalla,(255, 225, 255))
            texto_indice_dificultad = crear_botones(dificultades_texto[indice_dificultad], 0.3, 0.60, 0.4, 0.1, pantalla,(255, 225, 255))
            texto_indice_volumen = crear_botones(volumen_texto[indice_volumen], 0.3, 0.77, 0.4, 0.1, pantalla,(255, 225, 255))
            texto_volver = crear_botones(configuraciones[3], 0.39, 0.89, 0.2, 0.1, pantalla,(255, 225, 255))
            
            botones_configuracion_decrementar = crear_listado_botones(decrementos, 0.22, 0.44, 0.07, 0.1, pantalla, 0.15, (255, 225, 255))
            botones_configuracion_incrementar = crear_listado_botones(incrementos, 0.72, 0.44, 0.07, 0.1, pantalla, 0.15,(255, 225, 255))
            mostrar_texto_separado(configuraciones, 0.5, 0.46, 0.17, pantalla, color=(228, 177, 240))

            if evento.type == MOUSEBUTTONDOWN and evento.button == 1 and click_procesado == False:
                click_procesado = True
                click_sound.play()
                if pygame.Rect.collidepoint(texto_volver, evento.pos):
                        pantalla_actual = "Menu"
                #resolucion
                if pygame.Rect.collidepoint(botones_configuracion_decrementar[0], evento.pos):
                    if indice_resolucion > 0:
                        indice_resolucion -= 1
                        pantalla = pygame.display.set_mode(resoluciones_valores[indice_resolucion])
                        fondo_menu = pygame.transform.scale(pygame.image.load("archivos/fondo_menu.png"), pantalla.get_size())
                        fondo_sudoku = pygame.transform.scale(pygame.image.load("archivos/fondo_partida.jpg"), pantalla.get_size())
                        fondo_config = pygame.transform.scale(pygame.image.load("archivos\configuracion_fondo.jpg"), pantalla.get_size())
                        fondo_leaderboard = pygame.transform.scale(pygame.image.load("archivos/fondo_leaderboardd.jpg"), pantalla.get_size())

                if pygame.Rect.collidepoint(botones_configuracion_incrementar[0], evento.pos):
                    if indice_resolucion < len(resoluciones_texto) - 1:
                        indice_resolucion += 1
                        pantalla = pygame.display.set_mode(resoluciones_valores[indice_resolucion])
                        fondo_menu = pygame.transform.scale(pygame.image.load("archivos/fondo_menu.png"), pantalla.get_size())
                        fondo_sudoku = pygame.transform.scale(pygame.image.load("archivos/fondo_partida.jpg"), pantalla.get_size())
                        fondo_config = pygame.transform.scale(pygame.image.load("archivos\configuracion_fondo.jpg"), pantalla.get_size())
                        fondo_leaderboard = pygame.transform.scale(pygame.image.load("archivos/fondo_leaderboardd.jpg"), pantalla.get_size())

                #dificultad
                if pygame.Rect.collidepoint(botones_configuracion_decrementar[1], evento.pos):
                    if indice_dificultad > 0:
                        indice_dificultad -= 1
                if pygame.Rect.collidepoint(botones_configuracion_incrementar[1], evento.pos):
                    if indice_dificultad < len(dificultades_texto) - 1:
                        indice_dificultad += 1

                #volumen
                if pygame.Rect.collidepoint(botones_configuracion_decrementar[2], evento.pos):
                    if indice_volumen > 0:
                        indice_volumen -= 1
                        pygame.mixer.music.set_volume(obtener_volumen(volumen_texto, indice_volumen))
                if pygame.Rect.collidepoint(botones_configuracion_incrementar[2], evento.pos):
                    if indice_volumen < len(volumen_texto) - 1:
                        indice_volumen += 1
                        pygame.mixer.music.set_volume(obtener_volumen(volumen_texto, indice_volumen))
                        
            if evento.type == MOUSEBUTTONUP and evento.button == 1:
                click_procesado = False 

        elif pantalla_actual == "Jugar":
            ver_puntaje = None
            volver = None

            pantalla.fill(blanco)
            pantalla.blit(fondo_sudoku, (0, 0))
            if partida_iniciada == False:
                
                sudoku = {
                "solucion": crear_tablero(),
                "jugador": None,
                "editable": None,
                "rectangulos": crear_matriz(9,9,None)
                }

                sudoku["jugador"] = ocultar_celdas(sudoku["solucion"], dificultades_celdas_ocultas[indice_dificultad])
                sudoku["editable"] = crear_matriz_editable(sudoku["jugador"])

                tiempo_inicio_partida = pygame.time.get_ticks()
                partida_iniciada = True
                estado_partida = "continua"
                contador_errores = 0
                celda_seleccionada = None
                puntaje_registrado = False
                nickname_aprobado = False
            else:
                dibujar_tablero(sudoku, pantalla, 0.05, 0.05, 0.40, 0.60, celda_seleccionada=celda_seleccionada)
            
            minutos, segundos = obtener_tiempo_formateado(tiempo_inicio_partida)
            boton_volver = crear_botones("Volver", 0.05, 0.83, 0.9, 0.1, pantalla,blanco)
            titulo_tiempo = dibujar_texto("Tiempo", 0.75, 0.10,pantalla,blanco,tamaño_fuente=10)
            rectangulo_tiempo = crear_botones(f"{minutos:02d}:{segundos:02d}", 0.61, 0.12, 0.3, 0.11, pantalla,blanco)
            titulo_errores = dibujar_texto("Errores", 0.75, 0.30,pantalla,blanco,tamaño_fuente=10)
            rectangulo_errores = crear_botones(str(contador_errores) + "/" + str(limite_errores), 0.61, 0.32, 0.3, 0.11, pantalla, blanco)
            titulo_dificultad = dibujar_texto("Dificultad", 0.75, 0.52,pantalla,blanco,tamaño_fuente=10)
            recantangulo_dificultad = crear_botones(dificultades_texto[indice_dificultad], 0.61, 0.54, 0.3, 0.11, pantalla,blanco)

            if estado_partida == "gana" or estado_partida == "pierde":
                fondo_modal = pygame.Surface((pantalla.get_width(), pantalla.get_height()))
                fondo_modal.set_alpha(200)
                fondo_modal.fill((0, 0, 0))
                pantalla.blit(fondo_modal, (0,0))
                rec_fin_partida = crear_botones("", 0.22, 0.20, 0.60, 0.52, pantalla, color=(254, 235, 246), width=0)
                
                if estado_partida == "gana":
                    if tiempo_fin_partida == 0:
                        tiempo_fin_partida = pygame.time.get_ticks()
                        duracion_total_partida = tiempo_fin_partida - tiempo_inicio_partida
                    puntaje_final = calcular_puntos(puntos_base, dificultades_multiplicador[indice_dificultad], contador_errores, tiempo_inicio_partida)
                    ver_puntaje = crear_botones("Puntaje", 0.40, 0.60, 0.2, 0.1, pantalla,color=(0,0,0))
                    crear_nick_name = crear_botones("", 0.38, 0.38, 0.25, 0.20, pantalla, color=(0,0,0))
                    nickname = dibujar_texto("Nickname", 0.50, 0.34, pantalla, (0,0,0), tamaño_fuente=10)
                    
                    if mensaje_advertencia != "":
                        dibujar_texto(mensaje_advertencia, 0.50, 0.28, pantalla, (255,63,51))

                    texto_nombre = fuente.render(nombre_usuario, True, (0,0,0))
                    nick_centro = texto_nombre.get_rect(center=crear_nick_name.center)
                    pantalla.blit(texto_nombre, nick_centro)

                    pygame.draw.rect(pantalla, blanco, ver_puntaje, 2)
                    ganaste = dibujar_texto(f"Ganaste con {str(puntaje_final)} puntos!!", 0.50, 0.25, pantalla, (0,0,0), tamaño_fuente=20)

                elif estado_partida == "pierde":
                    volver = crear_botones("Volver", 0.40, 0.60, 0.2, 0.1, pantalla, (0,0,0))
                    pygame.draw.rect(pantalla, blanco, volver, 2)
                    perdiste = dibujar_texto("Oh, perdiste", 0.50, 0.26, pantalla,(0,0,0),tamaño_fuente=20)

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if evento.type == MOUSEBUTTONDOWN and evento.button == 1:
                    click_sound.play()
                    if boton_volver.collidepoint(evento.pos):
                        pantalla_actual = "Menu" 
                        partida_iniciada = False 
                        contador_errores = 0
                        tiempo_inicio_partida = 0
                        tiempo_fin_partida = 0
                        duracion_total_partida = 0
                        celda_seleccionada = None

                    celda_seleccionada = click_en_celda(sudoku, evento.pos)

                    if estado_partida == "gana":
                        if ver_puntaje and ver_puntaje.collidepoint(evento.pos) and nickname_aprobado:
                            click_sound.play()
                            partida_iniciada = False 
                            pantalla_actual = "Puntaje"

                    if estado_partida == "pierde":
                        if volver and volver.collidepoint(evento.pos):
                            click_sound.play()
                            partida_iniciada = False 
                            pantalla_actual = "Menu"

                if evento.type == pygame.KEYDOWN:
                    if estado_partida == "continua":
                        if celda_seleccionada != None and sudoku["editable"][celda_seleccionada[0]][celda_seleccionada[1]] == True:
                            fila, col = celda_seleccionada
                            if evento.key == pygame.K_DELETE:
                                sudoku["jugador"][fila][col] = 0
                            elif ingreso_posible(ingresos_posibles, evento.unicode):
                                numero_ingresado = int(evento.unicode)
                                sudoku["jugador"][fila][col] = numero_ingresado
                                if sudoku["jugador"][fila][col] != sudoku["solucion"][fila][col]: 
                                    contador_errores += 1


                    if estado_partida == "gana":
                        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                            if crear_nick_name.collidepoint(evento.pos):
                                puede_escribir = True
                            else:
                                puede_escribir = False

                        if evento.type == pygame.KEYDOWN and puede_escribir:
                            if evento.key == pygame.K_RETURN:
                                if leaderboard_creado == False:
                                    inicializar_csv(ruta_leaderboard, encabezado)
                                    leaderboard_creado = True

                                lista_leaderboard = parsear_csv_a_lista_de_diccionarios(ruta_leaderboard)

                                if contenido_nombre_valido(nombre_usuario) and len(nombre_usuario) >= 3:
                                    if es_usuario_repetido(nombre_usuario, lista_leaderboard):
                                        actualizado = mejor_puntuacion_personal(ruta_leaderboard, nombre_usuario, puntaje_final, duracion_total_partida, dificultades_texto[indice_dificultad], lista_leaderboard)
                                        if actualizado:
                                            puntaje_registrado = True
                                            mensaje_advertencia = "Nickname en uso, puntaje actualizado"
                                        else:
                                            mensaje_advertencia = "Nickname en uso, no superaste tu record"
                                    else:
                                        agregar_linea(ruta_leaderboard, nombre_usuario, dificultades_texto[indice_dificultad], puntaje_final, duracion_total_partida)
                                        puntaje_registrado = True
                                        mensaje_advertencia = "Nickname valido"

                                    nickname_aprobado = True
                                else:
                                    mensaje_advertencia = "Nickname inválido"
                                    nickname_aprobado = False

                            elif evento.key == pygame.K_BACKSPACE:
                                nombre_usuario = nombre_usuario[:-1]
                            else:
                                if evento.unicode:  
                                    valor_ascii = ord(evento.unicode)
                                    if ((48 <= valor_ascii and valor_ascii <= 57) or (65 <= valor_ascii and valor_ascii <= 90) or (97 <= valor_ascii and valor_ascii <= 122)) and (len(nombre_usuario) < 15):
                                        nombre_usuario += evento.unicode

            estado_partida = verificar_estado_partida(sudoku["solucion"], sudoku["jugador"], contador_errores, 3)                    

        elif pantalla_actual == "Puntaje":
            if musica_puntaje_reproducida == False:
                pygame.mixer.music.load('archivos/leaderboard_song2.mp3')
                pygame.mixer.music.set_volume(obtener_volumen(volumen_texto, indice_volumen))
                pygame.mixer.music.play(-1)
                musica_menu_reproducida = False 
                musica_puntaje_reproducida = True
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                pantalla.fill(blanco)
                pantalla.blit(fondo_leaderboard, (0,0))
                boton_volver = crear_botones("Volver", 0.75, 0.94, 0.2, 0.05, pantalla, (255,255,255))
                leaderboard_titulo = dibujar_texto("Tabla Puntajes", 0.50, 0.04, pantalla, blanco, tamaño_fuente=10)
                if leaderboard_creado == False:
                    inicializar_csv(ruta_leaderboard, encabezado)
                    leaderboard_creado = True
                lista_leaderboard = parsear_csv_a_lista_de_diccionarios(ruta_leaderboard)
                ordenar_leaderboard(lista_leaderboard)
                mostrar_leaderboard(lista_leaderboard, 0.13, 0.09, pantalla, color=(255,255,255), porcentaje_alto_fila=0.08, porcentaje_ancho_columna=0.20)
                if puntaje_registrado == False and nombre_usuario != "" and puntaje_final > 0 and duracion_total_partida > 0 and es_usuario_repetido(nombre_usuario, lista_leaderboard) == False: 
                    agregar_linea(ruta_leaderboard, nombre_usuario, dificultades_texto[indice_dificultad], puntaje_final,int(duracion_total_partida))
                    lista_leaderboard = parsear_csv_a_lista_de_diccionarios(ruta_leaderboard)
                    ordenar_leaderboard(lista_leaderboard)
                    puntaje_registrado = True
                if evento.type == MOUSEBUTTONDOWN and evento.button == 1:
                    click_sound.play()
                    if boton_volver.collidepoint(evento.pos):
                            pantalla_actual = "Menu"  

        pygame.display.update()