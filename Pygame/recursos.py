import pygame

NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)


def actualizar_pantalla():
    
    pygame.display.flip()

def crear_ventana ():
    """
    Configura la ventana principal y carga los recursos gráficos iniciales.
    
    Returns:
        tuple: Contiene la superficie de la ventana, el fondo del menú, el fondo del juego y la imagen del corazón.
    """
    ventana = pygame.display.set_mode((1280, 720))
    pygame.display.set_caption("Juego de Trivia")
    icono = pygame.image.load("icono.png")
    pygame.display.set_icon(icono)

    fondo_menu = pygame.image.load("fondo_menu.png")
    fondo_menu = pygame.transform.scale(fondo_menu, (1280, 720))

    fondo_juego = pygame.image.load("fondo_juego.jpg")
    fondo_juego = pygame.transform.scale(fondo_juego, (1280, 720))

    try:
        corazon_img = pygame.image.load("corazon.png")
        corazon_img = pygame.transform.scale(corazon_img, (45, 45))
    except pygame.error:
        print("Advertencia: No se pudo cargar 'corazon.png'.")
        corazon_img = None

    return ventana, fondo_menu, fondo_juego, corazon_img

def obtener_fuente(tamaño):
    """
    Carga la fuente personalizada del juego o una por defecto si falla.

    Args:
        tamaño
    (int): El tamaño de la fuente deseada.

    Returns:
        pygame.font.Font: La fuente predeterminada de Python si hay algun errror encontrando la fuente.
    """
    try:
        return pygame.font.Font("fuente.ttf", tamaño)
    except FileNotFoundError:
        # Si no encuentra el archivo, usa la fuente predeterminada de Pygame
        return pygame.font.Font(None, tamaño) 
    
def iniciar_musica():
    """
    Inicializa y reproduce la música de fondo en bucle.
    
    Maneja errores de carga para evitar que el juego se cierre si falta el archivo.
    """
    try:
        pygame.mixer.music.load("musica.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1) # Reproduce la música en bucle infinito (-1 indica repetición constante)
    except pygame.error: # Si ocurre un error (por ejemplo, archivo no encontrado o formato incorrecto)
        pass

def sonido_correcto():
    """
    Carga y reproduce el sonido de respuesta correcta.
    """
    try:
        sonido = pygame.mixer.Sound("respuesta correcta.mp3")
        sonido.set_volume(0.5)
        sonido.play()
    except pygame.error:
        pass

def sonido_incorrecto():
    """
    Carga y reproduce el sonido de respuesta incorrecta.
    """
    try:
        sonido = pygame.mixer.Sound("respuesta incorrecta.mp3")
        sonido.set_volume(0.5)
        sonido.play()
    except pygame.error:
        pass
