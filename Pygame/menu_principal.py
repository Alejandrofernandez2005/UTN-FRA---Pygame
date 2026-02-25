import pygame
pygame.init()

import recursos
import capturar_eventos
import botones
import funciones_archivos
from cronometro import Cronometro
import random

DURACION_RESULTADO = 1500 # en milisegundos
MAX_PREGUNTAS = 7
VIDAS_INICIALES = 3
ARCHIVO_ESTADISTICAS = "estadisticas.json"

def dibujar_vidas(ventana, vidas, img):
    if img:
        for i in range(vidas):
            ventana.blit(img, (15 + i * 50, 15))

def main():
    ventana, fondo_menu, fondo_juego, corazon_img = recursos.crear_ventana()
    recursos.iniciar_musica()

    preguntas = funciones_archivos.cargar_preguntas("preguntas.csv")
    preguntas_disponibles = []
    pregunta_actual = None
    opciones_actuales = []
    rects_opciones_actuales = []

    juego_en_curso = True
    musica_en_curso = True
    pantalla_actual = "menu_principal"
    error_nombre_vacio = False
    error_nombre_existente = False

    input_texto = ""
    input_rectangulo = pygame.Rect(0, 0, 400, 55)
    input_rectangulo.center = (640, 400)

    resultado_respuesta = None
    tiempo_resultado_inicio = 0

    preguntas_contestadas = 0
    vidas_actuales = VIDAS_INICIALES
    cronometro = Cronometro(ventana, tiempo_inicial_segundos=120)
    tiempo_inicio_juego = 0

    while juego_en_curso:
        pos_mouse = pygame.mouse.get_pos()

        for evento in pygame.event.get():
            juego_en_curso = capturar_eventos.evento_cerrar_ventana(evento, juego_en_curso)
            musica_en_curso = capturar_eventos.colision_musica(evento, musica_en_curso)

            if pantalla_actual == "menu_principal":
                juego_en_curso = capturar_eventos.colision_boton_salir(evento, juego_en_curso)
                if capturar_eventos.colision_boton_tabla(evento):
                    pantalla_actual = "pantalla_estadisticas"
                if capturar_eventos.colision_boton_jugar(evento):
                    pantalla_actual = "Submenu_Jugar"

            elif pantalla_actual == "Submenu_Jugar":
                if capturar_eventos.colision_boton_retroceder(evento):
                    pantalla_actual = "menu_principal"
                    input_texto = ""
                    error_nombre_vacio = False
                    error_nombre_existente = False

                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_RETURN:
                        if not input_texto.strip():
                            error_nombre_vacio = True
                            error_nombre_existente = False
                        else:
                            estadisticas = funciones_archivos.cargar_estadisticas(ARCHIVO_ESTADISTICAS)
                            nombres_existentes = [stat['nombre'].lower() for stat in estadisticas]
                            if input_texto.strip().lower() in nombres_existentes:
                                error_nombre_existente = True
                                error_nombre_vacio = False
                            else:
                                error_nombre_vacio = False
                                error_nombre_existente = False
                                pantalla_actual = "pantalla_bienvenida"
                    else:
                        input_texto = capturar_eventos.evento_crear_usuario(evento, input_texto)
                        error_nombre_vacio = False
                        error_nombre_existente = False

            elif pantalla_actual == "pantalla_bienvenida":
                if evento.type == pygame.MOUSEBUTTONDOWN and botones.rect_continuar.collidepoint(evento.pos):
                    preguntas_contestadas = 0
                    vidas_actuales = VIDAS_INICIALES
                    preguntas_disponibles = preguntas.copy()
                    random.shuffle(preguntas_disponibles)
                    tiempo_inicio_juego = pygame.time.get_ticks()
                    pregunta_actual = preguntas_disponibles.pop() if preguntas_disponibles else None
                    if pregunta_actual:
                        cronometro.iniciar()
                        opciones_actuales = funciones_archivos.obtener_y_mezclar_opciones(pregunta_actual)
                        rects_opciones_actuales = []
                        pantalla_actual = "pantalla_juego"

            elif pantalla_actual == "pantalla_estadisticas":
                if capturar_eventos.colision_boton_retroceder(evento):
                    pantalla_actual = "menu_principal"

            elif pantalla_actual in ("pantalla_victoria", "pantalla_derrota"):
                if evento.type == pygame.MOUSEBUTTONDOWN and botones.rect_continuar.collidepoint(evento.pos):
                    pantalla_actual = "menu_principal"

            elif pantalla_actual == "pantalla_juego":
                resultado = capturar_eventos.manejar_clic_respuesta(evento, rects_opciones_actuales, pregunta_actual)
                if resultado:
                    if resultado == "correcta":
                        preguntas_contestadas += 1
                        recursos.sonido_correcto()
                    else:
                        vidas_actuales -= 1
                        recursos.sonido_incorrecto()
                        if preguntas_contestadas < MAX_PREGUNTAS - 1:
                            preguntas_contestadas += 1
                    resultado_respuesta = resultado
                    pantalla_actual = "mostrando_resultado"
                    tiempo_resultado_inicio = pygame.time.get_ticks()

        if pantalla_actual == "menu_principal":
            ventana.blit(fondo_menu, (0, 0))
            ventana.blit(botones.texto_titulo, botones.rect_titulo)
            capturar_eventos.dibujar_musica(pos_mouse, ventana, botones, musica_en_curso)
            capturar_eventos.evento_boton_jugar(pos_mouse, ventana, botones)
            capturar_eventos.evento_boton_tabla(pos_mouse, ventana, botones)
            capturar_eventos.evento_boton_salir(pos_mouse, ventana, botones)

        elif pantalla_actual == "pantalla_estadisticas":
            ventana.blit(fondo_menu, (0, 0))
            estadisticas = funciones_archivos.cargar_estadisticas(ARCHIVO_ESTADISTICAS)
            estadisticas_ordenadas = sorted(estadisticas, key=lambda x: x.get('tiempo_ms', 0))
            funciones_archivos.mostrar_estadisticas(ventana, estadisticas_ordenadas)
            capturar_eventos.dibujar_musica(pos_mouse, ventana, botones, musica_en_curso)
            capturar_eventos.evento_boton_retroceder(pos_mouse, ventana, botones)

        elif pantalla_actual == "Submenu_Jugar":
            ventana.blit(fondo_menu, (0, 0))
            ventana.blit(botones.texto_crear_usuario, botones.rect_crear_usuario)
            texto_superficie = botones.crear_texto_superficie(input_texto)
            ventana.blit(texto_superficie, (input_rectangulo.x + 5, input_rectangulo.y + 5))
            if error_nombre_vacio:
                ventana.blit(botones.texto_error_vacio, botones.rect_error_vacio)
            elif error_nombre_existente:
                ventana.blit(botones.texto_error_existente, botones.rect_error_existente)
            capturar_eventos.dibujar_musica(pos_mouse, ventana, botones, musica_en_curso)
            capturar_eventos.evento_boton_retroceder(pos_mouse, ventana, botones)

        elif pantalla_actual == "pantalla_bienvenida":
            ventana.blit(fondo_menu, (0, 0))
            ventana.blit(botones.texto_bienvenida, botones.rect_texto_bienvenida)
            ventana.blit(botones.texto_instruccion, botones.rect_texto_instruccion)
            if botones.rect_continuar.collidepoint(pos_mouse):
                ventana.blit(botones.texto_continuar_grande, botones.rect_continuar_grande)
            else:
                ventana.blit(botones.texto_continuar, botones.rect_continuar)
            capturar_eventos.dibujar_musica(pos_mouse, ventana, botones, musica_en_curso)

        elif pantalla_actual == "pantalla_juego":
            ventana.blit(fondo_juego, (0, 0))
            dibujar_vidas(ventana, vidas_actuales, corazon_img)
            cronometro.actualizar()
            cronometro.dibujar()
            if cronometro.tiempo_agotado():
                pantalla_actual = "pantalla_derrota"
            else:
                opcion_resaltada = capturar_eventos.manejar_hover_respuestas(pos_mouse, rects_opciones_actuales)
                if pregunta_actual:
                    funciones_archivos.mostrar_pregunta(ventana, pregunta_actual, preguntas_contestadas + 1)
                    rects_opciones_actuales = funciones_archivos.mostrar_respuestas(ventana, pregunta_actual, opciones_actuales, opcion_resaltada)
                capturar_eventos.dibujar_musica(pos_mouse, ventana, botones, musica_en_curso)

        elif pantalla_actual == "mostrando_resultado":
            ventana.blit(fondo_juego, (0, 0))
            dibujar_vidas(ventana, vidas_actuales, corazon_img)
            cronometro.actualizar()
            cronometro.dibujar()
            tiempo_actual = pygame.time.get_ticks()
            if tiempo_actual - tiempo_resultado_inicio > DURACION_RESULTADO:
                if vidas_actuales <= 0 or cronometro.tiempo_agotado():
                    pantalla_actual = "pantalla_derrota"
                elif preguntas_contestadas >= MAX_PREGUNTAS:
                    tiempo_juego_total = pygame.time.get_ticks() - tiempo_inicio_juego
                    funciones_archivos.guardar_estadistica(ARCHIVO_ESTADISTICAS, input_texto, vidas_actuales, tiempo_juego_total)
                    pantalla_actual = "pantalla_victoria"
                else:
                    if preguntas_disponibles:
                        pregunta_actual = preguntas_disponibles.pop()
                    if pregunta_actual:
                        opciones_actuales = funciones_archivos.obtener_y_mezclar_opciones(pregunta_actual)
                        rects_opciones_actuales = []
                        pantalla_actual = "pantalla_juego"
                    else:
                        pantalla_actual = "menu_principal"
            else:
                if resultado_respuesta == "correcta":
                    ventana.blit(botones.texto_respuesta_correcta, botones.rect_respuesa_correcta)
                else:
                    ventana.blit(botones.texto_respuesta_incorrecta, botones.rect_respuesa_incorrecta)
                    ventana.blit(botones.texto_restar_vida, botones.rect_restar_vida)

        elif pantalla_actual in ("pantalla_victoria", "pantalla_derrota"):
            ventana.blit(fondo_juego, (0, 0))
            if pantalla_actual == "pantalla_victoria":
                ventana.blit(botones.texto_victoria, botones.rect_texto_victoria)
            else:
                ventana.blit(botones.texto_derrota, botones.rect_texto_derrota)

            if botones.rect_continuar.collidepoint(pos_mouse):
                ventana.blit(botones.texto_continuar_grande, botones.rect_continuar_grande)
            else:
                ventana.blit(botones.texto_continuar, botones.rect_continuar)

        recursos.actualizar_pantalla()

    pygame.quit()
