import pygame
import recursos

class Cronometro:
    def __init__(self, ventana, tiempo_inicial_segundos=20):
        self.ventana = ventana
        self.tiempo_inicial_ms = tiempo_inicial_segundos * 1000
        self.fuente = recursos.obtener_fuente(40)
        self.color_texto = recursos.BLANCO
        self.tiempo_restante_ms = self.tiempo_inicial_ms
        self.activo = False
        self.tiempo_inicio_pregunta = 0

    def iniciar(self):
        """ Inicia o reinicia el cronómetro para una nueva pregunta. """
        self.activo = True
        self.tiempo_inicio_pregunta = pygame.time.get_ticks()
        self.tiempo_restante_ms = self.tiempo_inicial_ms

    def detener(self):
        """ Detiene el cronómetro, por ejemplo, cuando el usuario responde. """
        self.activo = False

    def actualizar(self):
        """ Actualiza el tiempo restante. Debe ser llamado en cada fotograma. """
        if self.activo:
            tiempo_transcurrido = pygame.time.get_ticks() - self.tiempo_inicio_pregunta
            self.tiempo_restante_ms = self.tiempo_inicial_ms - tiempo_transcurrido
            if self.tiempo_restante_ms < 0:
                self.tiempo_restante_ms = 0

    def tiempo_agotado(self):
        """ Devuelve True si el tiempo ha llegado a cero. """
        return self.activo and self.tiempo_restante_ms <= 0

    def dibujar(self):
        """ Dibuja el tiempo restante en la esquina superior derecha de la pantalla. """
        total_segundos = (self.tiempo_restante_ms + 999) // 1000  # Redondeo hacia arriba
        minutos = total_segundos // 60
        segundos = total_segundos % 60
        texto_tiempo = f"{minutos:02}:{segundos:02}"
        superficie_texto = self.fuente.render(texto_tiempo, True, self.color_texto)

        # Posicionar en la esquina superior derecha
        rect_texto = superficie_texto.get_rect(topright=(self.ventana.get_width() - 20, 15))
        self.ventana.blit(superficie_texto, rect_texto)