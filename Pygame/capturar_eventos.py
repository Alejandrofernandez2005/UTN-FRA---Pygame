import pygame
import botones

# ==========================================
# Menu principal
# ==========================================

def evento_cerrar_ventana(evento, juego_en_curso):
    """
    Maneja el evento de cierre de la ventana.
    """
    if evento.type == pygame.QUIT:
        return False
    return juego_en_curso

def evento_boton_jugar(pos_mouse, ventana, botones):
    """
    Maneja el evento de que al pasar el mouse por arriba, el texto se haga grande.
    """
    
    if botones.rect_jugar.collidepoint(pos_mouse):
        ventana.blit(botones.texto_jugar_grande, botones.rect_jugar_grande)
    else:
        ventana.blit(botones.texto_jugar, botones.rect_jugar)

def evento_boton_tabla(pos_mouse, ventana, botones):
    """
    Maneja el evento de que al pasar el mouse por arriba, el texto se haga grande.
    """

    if botones.rect_tabla.collidepoint(pos_mouse):
        ventana.blit(botones.texto_tabla_grande, botones.rect_tabla_grande)
    else:
        ventana.blit(botones.texto_tabla, botones.rect_tabla)

def colision_boton_salir(evento, juego_en_curso):
    """
    Maneja los eventos de clic del mouse en los botones del menú.
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if botones.rect_salir.collidepoint(evento.pos):
            return False 
    return juego_en_curso

def dibujar_musica(pos_mouse, ventana, botones, musica_en_curso):
    """
    Maneja el evento de que al pasar el mouse por arriba, el texto se haga grande.
    """
    if musica_en_curso == True:
        if botones.rect_musica_on.collidepoint(pos_mouse):
            ventana.blit(botones.texto_musica_on_grande, botones.rect_musica_on_grande)
        else:
            ventana.blit(botones.texto_musica_on, botones.rect_musica_on)
    else:
        if botones.rect_musica_off.collidepoint(pos_mouse):
            ventana.blit(botones.texto_musica_off_grande, botones.rect_musica_off_grande)
        else:
            ventana.blit(botones.texto_musica_off, botones.rect_musica_off)

def colision_musica(evento, musica_en_curso):
    """
    Maneja los eventos de clic del mouse en los botones de musica.
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if botones.rect_musica_on.collidepoint(evento.pos):
            if musica_en_curso:
                pygame.mixer.music.pause()
            else:
                pygame.mixer.music.unpause()
            return not musica_en_curso 
    return musica_en_curso

def evento_boton_salir(pos_mouse, ventana, botones):
    """
    Maneja el evento de que al pasar el mouse por arriba, el texto se haga grande.
    """
    if botones.rect_salir.collidepoint(pos_mouse):
        ventana.blit(botones.texto_salir_grande, botones.rect_salir_grande)
    else:
        ventana.blit(botones.texto_salir, botones.rect_salir)

def colision_boton_jugar(evento):
    """
    Maneja el evento de clic en el botón "Jugar".
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if botones.rect_jugar.collidepoint(evento.pos):
            return True
    return False

def colision_boton_tabla(evento):
    """
    Maneja el evento de clic en el botón "Clasificación".
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if botones.rect_tabla.collidepoint(evento.pos):
            return True
    return False

# ==========================================
# Boton Jugar
# ==========================================

def evento_crear_usuario(evento, input_texto):
    
            if evento.type == pygame.KEYDOWN: # Captura las teclas
                if evento.key == pygame.K_BACKSPACE: # Captura la tecla de "Delete"
                    input_texto = input_texto[:-1] # Borra el último carácter del texto
                elif evento.key != pygame.K_RETURN:
                    if len(input_texto) < 11: # Limita el texto a un máximo de 11 caracteres
                        input_texto += evento.unicode
                        
            return input_texto

def evento_enter(evento):
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_RETURN:
            return True
    return False


# ==========================================
# Boton Retroceder
# ==========================================

def evento_boton_retroceder(pos_mouse, ventana, botones):
    """
    Maneja el evento de que al pasar el mouse por arriba, el texto se haga grande.
    """
    if botones.rect_retroceder.collidepoint(pos_mouse):
        ventana.blit(botones.texto_retroceder_grande, botones.rect_retroceder_grande)
    else:
        ventana.blit(botones.texto_retroceder, botones.rect_retroceder)

def colision_boton_retroceder(evento):
    """
    Maneja el evento de clic en el botón "Retroceder".
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        if botones.rect_retroceder.collidepoint(evento.pos):
            return True
    return False

# ==========================================
# Pantalla de Juego
# ==========================================

def manejar_hover_respuestas(pos_mouse, rects_opciones):
    """
    Verifica si el mouse está sobre alguna de las opciones de respuesta.
    Devuelve la opción resaltada.
    """
    for opcion, rect in rects_opciones:
        if rect.collidepoint(pos_mouse):
            return opcion
    return None

def manejar_clic_respuesta(evento, rects_opciones, pregunta_actual):
    """
    Maneja el clic en una respuesta, verificando si es correcta.
    Devuelve "correcta", "incorrecta" o None.
    """
    if evento.type == pygame.MOUSEBUTTONDOWN:
        for opcion_texto, rect in rects_opciones:
            if rect.collidepoint(evento.pos):
                if opcion_texto == pregunta_actual['respuesta_correcta']:
                    return "correcta"
                else:
                    return "incorrecta"
    return None
