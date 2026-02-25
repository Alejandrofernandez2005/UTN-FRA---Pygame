import pygame
import recursos

# ==========================================
# Fuentes
# ==========================================

# Fuente del titulo mas grande, para que se note mas de las demas
fuente_titulo = recursos.obtener_fuente(120) 

# Fuente normal para los botones
fuente = recursos.obtener_fuente(35) 

# Fuente grande para cuando el moouse pase por arriba
fuente_grande = recursos.obtener_fuente(45) 

# Fuente normal para el boton musica
fuente_musica = recursos.obtener_fuente(20) 

# Fuente grande para cuando el moouse pase por arriba
fuente_musica_grande = recursos.obtener_fuente(25)

# Fuente texto bienvenida

fuente_bienvenida = recursos.obtener_fuente(22)
fuente_instrucciones = recursos.obtener_fuente(20)


# Texto Victoria
fuente_victoria = recursos.obtener_fuente(30)

# Texto Derrota
fuente_derrota = recursos.obtener_fuente(40)

# Fuente del error en los usuarios
fuente_error = recursos.obtener_fuente(25)



# ==========================================
# Botones
# ==========================================

# Titulo del juego

# Crea el boton de jugar (la imagen con el texto)
texto_titulo = fuente_titulo.render("Trivia", True, recursos.BLANCO) 
# Crea el rectángulo para posicionar el texto
rect_titulo = texto_titulo.get_rect(center=(640, 150))

# ==========================================
# Jugar
# ==========================================

# Crea la forma del boton (el rectangulo para ubicarlo)
texto_jugar = fuente.render("Jugar", True, recursos.BLANCO) 
# Crea el rectángulo para posicionar el texto
rect_jugar = texto_jugar.get_rect(center=(640, 300)) 

# Crea el boton para cuando el mouse este por encima
texto_jugar_grande = fuente_grande.render("Jugar", True, recursos.BLANCO) 
rect_jugar_grande = texto_jugar_grande.get_rect(center=(640, 300))

# ==========================================
# Tabla
# ==========================================

# Crea el boton de jugar (la imagen con el texto)
texto_tabla = fuente.render("Clasificación", True, recursos.BLANCO) 
# Crea el rectángulo para posicionar el texto
rect_tabla = texto_tabla.get_rect(center=(640, 400)) 

# Crea el boton para cuando el mouse este por encima
texto_tabla_grande = fuente_grande.render("Clasificación", True, recursos.BLANCO) 
rect_tabla_grande = texto_tabla_grande.get_rect(center=(640, 400))

# ==========================================
# Salir
# ==========================================

# Crea el boton de jugar (la imagen con el texto)
texto_salir = fuente.render("Salir", True, recursos.BLANCO) 
# Crea el rectángulo para posicionar el texto
rect_salir = texto_salir.get_rect(center=(640, 500)) 

# Crea el boton el boton para cuando el mouse este por encima
texto_salir_grande = fuente_grande.render("Salir", True, recursos.BLANCO)
rect_salir_grande = texto_salir_grande.get_rect(center=(640, 500)) 

# ==========================================
# Retroceder
# ==========================================

# Crea el boton de retroceder (la imagen con el texto)
texto_retroceder = fuente_musica.render("Atras", True, recursos.BLANCO)
# Crea el rectángulo para posicionar el texto
rect_retroceder = texto_retroceder.get_rect(bottomleft=(30, 700))

# Crea el boton para cuando el mouse este por encima
texto_retroceder_grande = fuente_musica_grande.render("Atras", True, recursos.BLANCO)
rect_retroceder_grande = texto_retroceder_grande.get_rect(bottomleft=(30, 700))

# ==========================================
# Musica
# ==========================================

# Boton de Musica (Estado Activado)
# Crea el boton de jugar (la imagen con el texto)
texto_musica_on = fuente_musica.render("Musica: Activada", True, recursos.BLANCO) 

# Crea el rectángulo para posicionar el texto
rect_musica_on = texto_musica_on.get_rect(bottomright=(1250, 700))  

# Crea el boton el boton para cuando el mouse este por encima
texto_musica_on_grande = fuente_musica_grande.render("Musica: Activada", True, recursos.BLANCO) 
rect_musica_on_grande = texto_musica_on_grande.get_rect(bottomright=(1250, 700)) 

# Boton de Musica (Estado Desactivado)
# Crea el boton de jugar (la imagen con el texto)
texto_musica_off = fuente_musica.render("Musica: Desactivada", True, recursos.BLANCO) 

# Crea el rectángulo para posicionar el texto
rect_musica_off = texto_musica_off.get_rect(bottomright=(1250, 700)) 

# Crea el boton el boton para cuando el mouse este por encima
texto_musica_off_grande = fuente_musica_grande.render("Musica: Desactivada", True, recursos.BLANCO) 
rect_musica_off_grande = texto_musica_off_grande.get_rect(bottomright=(1250, 700)) 

# ==========================================
# Boton crear usuario
# ==========================================

# Crear el boton para crear el usuario (la imagen con el texto)
texto_crear_usuario = fuente.render("Ingrese su nombre:", True, recursos.BLANCO)

# Crea el rectángulo para posicionar el texto
rect_crear_usuario = texto_crear_usuario.get_rect(center=(640, 330))

def crear_texto_superficie(input_texto):
    texto_superficie = fuente.render(input_texto, True, recursos.BLANCO)
    return texto_superficie

texto_error_vacio = fuente_error.render("No se puede ingresar un usuario vacio", True, recursos.ROJO)
rect_error_vacio = texto_error_vacio.get_rect(center=(640, 450))

texto_error_existente = fuente_error.render("Ese nombre ya existe", True, recursos.ROJO)
rect_error_existente = texto_error_existente.get_rect(center=(640, 450))

# ==========================================
# Pantalla Bienvenida
# ==========================================

# Crea el texto con su fuente
texto_bienvenida = fuente_bienvenida.render("Bienvenido al juego de Trivia de preguntas y respuestas.", True, recursos.BLANCO)

# Crea el rectángulo para posicionar el texto
rect_texto_bienvenida = texto_bienvenida.get_rect(center=(640, 250))

# Crea el texto con su fuente
texto_instruccion = fuente_instrucciones.render("Intenta responder las 7 preguntas en el menor tiempo posible.", True, recursos.BLANCO)

# Crea el rectángulo para posicionar el texto
rect_texto_instruccion = texto_instruccion.get_rect(center=(640, 300))

# ==========================================
# Boton Continuar
# ==========================================

# Crea el texto con su fuente
texto_continuar = fuente.render("Continuar", True, recursos.BLANCO)

# Crea el rectángulo para posicionar el texto
rect_continuar = texto_continuar.get_rect(center=(640, 400))

# Crea el boton el boton para cuando el mouse este por encima
texto_continuar_grande = fuente_grande.render("Continuar", True, recursos.BLANCO)
rect_continuar_grande = texto_continuar_grande.get_rect(center=(640, 400))


# ==========================================
# Pantallas de Fin de Juego y Resultado
# ==========================================

# Respuesta Correcta

texto_respuesta_correcta = fuente.render("¡Correcto!", True, recursos.VERDE)
rect_respuesa_correcta = texto_respuesta_correcta.get_rect(center=(640, 360))

# Respuesta Incorrecta

texto_respuesta_incorrecta = fuente.render("Incorrecto", True, recursos.ROJO)
rect_respuesa_incorrecta = texto_respuesta_incorrecta.get_rect(center=(640, 360))

# Texto se te restara una vida

texto_restar_vida = fuente.render("Se te restara una vida", True, recursos.BLANCO)
rect_restar_vida = texto_restar_vida.get_rect(center=(640, 410))


# ==========================================
# Pantalla Victoria
# ==========================================

texto_victoria = fuente_victoria.render("¡Felicitaciones ganaste el juego!", True, recursos.BLANCO)
rect_texto_victoria = texto_victoria.get_rect(center=(640, 250))

# ==========================================
# Pantalla Derrota
# ==========================================

texto_derrota = fuente_derrota.render("Perdiste el juego", True, recursos.BLANCO)
rect_texto_derrota = texto_derrota.get_rect(center=(640, 250))
