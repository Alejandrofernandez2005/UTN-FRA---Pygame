import csv # Se mantiene para cargar las preguntas
import random
import pygame
import recursos

def cargar_preguntas(archivo_csv):
    """
    Carga las preguntas desde un archivo CSV.
    """
    preguntas = []
    try:
        with open(archivo_csv, 'r', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file)
            for row in reader:
                preguntas.append(row)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo_csv}")
    return preguntas

def obtener_pregunta_aleatoria(preguntas):
    """
    Devuelve una pregunta aleatoria de la lista.
    """
    if not preguntas:
        return None
    return random.choice(preguntas)

def mostrar_pregunta(ventana, pregunta, numero_pregunta):
    """
    Muestra la pregunta en la pantalla, ajustando el texto si es muy largo.
    Muestra la categoría y la pregunta en la pantalla, ajustando el texto si es muy largo.
    """
    if not pregunta:
        return

    fuente_categoria = recursos.obtener_fuente(30)
    fuente_pregunta = recursos.obtener_fuente(40)
    color_texto = recursos.BLANCO
    ancho_maximo = 1100  # Ancho máximo en píxeles para el texto
    centro_x = ventana.get_rect().centerx
    centro_y_bloque = 180  # El centro vertical para el bloque de texto

    # 1. Dividir el texto en líneas que quepan en el ancho máximo
    palabras = pregunta['enunciado'].split(' ')
    lineas_texto = []
    linea_actual = ""

    for palabra in palabras:
        linea_prueba = f"{linea_actual}{palabra} "
        if fuente_pregunta.size(linea_prueba)[0] < ancho_maximo:
            linea_actual = linea_prueba
        else:
            lineas_texto.append(linea_actual.strip())
            linea_actual = f"{palabra} "
    lineas_texto.append(linea_actual.strip())

    # 2. Renderizar las líneas y calcular la posición para centrar el bloque
    superficies_renderizadas = [fuente_pregunta.render(linea, True, color_texto) for linea in lineas_texto]
    altura_linea = fuente_pregunta.get_linesize()
    altura_total_bloque = len(superficies_renderizadas) * altura_linea
    pos_y_inicial = centro_y_bloque - (altura_total_bloque / 2)

    # Dibuja los encabezados (número de pregunta y categoría)
    pos_y_encabezado = pos_y_inicial - 10  # Posición 'bottom' para el elemento más bajo del encabezado

    # Dibuja la categoría
    if pregunta.get('categoria'):
        texto_categoria = f"Categoría: {pregunta['categoria']}"
        superficie_categoria = fuente_categoria.render(texto_categoria, True, color_texto)
        rect_categoria = superficie_categoria.get_rect(centerx=centro_x, bottom=pos_y_encabezado)
        ventana.blit(superficie_categoria, rect_categoria)
        # Actualiza la posición para el siguiente elemento, que irá encima
        pos_y_encabezado = rect_categoria.top - 10

    # Dibuja el número de la pregunta encima de la categoría
    texto_numero = f"Pregunta {numero_pregunta}"
    superficie_numero = fuente_categoria.render(texto_numero, True, color_texto)
    rect_numero = superficie_numero.get_rect(centerx=centro_x, bottom=pos_y_encabezado)
    ventana.blit(superficie_numero, rect_numero)

    # 3. Dibujar cada línea en la pantalla
    pos_y_actual = pos_y_inicial
    for superficie in superficies_renderizadas:
        rect = superficie.get_rect(centerx=centro_x, top=pos_y_actual)
        ventana.blit(superficie, rect)
        pos_y_actual += altura_linea

def obtener_y_mezclar_opciones(pregunta):
    """
    Obtiene todas las opciones de una pregunta, incluida la correcta, y las devuelve mezcladas.
    """
    if not pregunta:
        return []
    
    opciones = []
    keys = ['opcion_1', 'opcion_2', 'opcion_3', 'respuesta_correcta']
    for key in keys:
        if pregunta.get(key):
            opciones.append(pregunta.get(key))
    random.shuffle(opciones)
    return opciones

def mostrar_respuestas(ventana, pregunta, opciones, opcion_resaltada=None):
    """
    Muestra las opciones de respuesta. El texto se agranda al pasar el mouse por encima,
    pero las demás opciones no se mueven.
    Devuelve una lista de tuplas con el texto de la opción y su rectángulo.
    """
    if not pregunta or not opciones:
        return []

    fuente_normal = recursos.obtener_fuente(30)
    fuente_grande = recursos.obtener_fuente(35)
    color_texto = recursos.BLANCO
    ancho_maximo = 800
    centro_x = ventana.get_rect().centerx
    pos_y_actual = 280
    rects_opciones = []

    def _wrap_text(text, font):
        """Helper interno para dividir texto en líneas."""
        palabras = text.split(' ')
        lineas = []
        linea_actual = ""
        for palabra in palabras:
            linea_prueba = f"{linea_actual}{palabra} "
            if font.size(linea_prueba)[0] < ancho_maximo:
                linea_actual = linea_prueba
            else:
                lineas.append(linea_actual.strip())
                linea_actual = f"{palabra} "
        lineas.append(linea_actual.strip())
        return lineas

    # 1. Calcular la altura máxima (con fuente grande) para cada opción para reservar el espacio.
    layouts = []
    for opcion_texto in opciones:
        lineas_grandes = _wrap_text(opcion_texto, fuente_grande)
        altura_slot = len(lineas_grandes) * fuente_grande.get_linesize()
        ancho_slot = max((fuente_grande.size(linea)[0] for linea in lineas_grandes), default=0)
        layouts.append({'altura': altura_slot, 'ancho': ancho_slot})

    # 2. Dibujar cada opción en su espacio reservado.
    for i, opcion_texto in enumerate(opciones):
        altura_slot, ancho_slot = layouts[i]['altura'], layouts[i]['ancho']
        fuente_actual = fuente_grande if opcion_texto == opcion_resaltada else fuente_normal
        lineas_actuales = _wrap_text(opcion_texto, fuente_actual)
        altura_texto_actual = len(lineas_actuales) * fuente_actual.get_linesize()
        rect_opcion = pygame.Rect(0, 0, ancho_slot, altura_slot)
        rect_opcion.centerx, rect_opcion.top = centro_x, pos_y_actual
        rects_opciones.append((opcion_texto, rect_opcion))
        pos_y_dibujo = pos_y_actual + (altura_slot - altura_texto_actual) / 2
        for linea in lineas_actuales:
            superficie = fuente_actual.render(linea, True, color_texto)
            rect = superficie.get_rect(centerx=centro_x, top=pos_y_dibujo)
            ventana.blit(superficie, rect)
            pos_y_dibujo += fuente_actual.get_linesize()
        pos_y_actual += altura_slot + 55

    return rects_opciones

def guardar_estadistica(archivo_json, nombre, vidas, tiempo_ms):
    """
    Guarda el resultado de una partida en un archivo JSON.
    La escritura se hace manualmente sin la biblioteca json.
    """
    try:
        estadisticas = cargar_estadisticas(archivo_json)
    except Exception:
        estadisticas = []

    nueva_estadistica = {
        "nombre": nombre,
        "vidas": vidas,
        "tiempo_ms": tiempo_ms
    }
    estadisticas.append(nueva_estadistica)

    try:
        with open(archivo_json, 'w', encoding='utf-8') as file:
            file.write('[\n')
            for i, stat in enumerate(estadisticas):
                nombre_escapado = stat['nombre'].replace('"', '\\"')
                linea = f'  {{"nombre": "{nombre_escapado}", "vidas": {stat["vidas"]}, "tiempo_ms": {stat["tiempo_ms"]}}}'
                file.write(linea)
                if i < len(estadisticas) - 1:
                    file.write(',\n')
                else:
                    file.write('\n')
            file.write(']')
    except IOError:
        print(f"Error: No se pudo escribir en el archivo {archivo_json}")

def cargar_estadisticas(archivo_json):
    """
    Carga las estadísticas desde un archivo JSON.
    El parseo se hace manualmente sin la biblioteca json.
    """
    estadisticas = []
    try:
        with open(archivo_json, 'r', encoding='utf-8') as file:
            contenido = file.read()
            if not contenido.strip() or len(contenido.strip()) <= 2:
                return []
            contenido_objetos = contenido.strip()[1:-1].strip()
            if not contenido_objetos:
                return []
            
            # Los objetos JSON en el archivo están separados por '},\n'.
            # Al hacer split por este delimitador, a todos los fragmentos resultantes (excepto el último)
            # les faltará la llave de cierre '}'.
            objetos_crudos = contenido_objetos.split('},\n')
            
            objetos_str = []
            for i, s in enumerate(objetos_crudos):
                if i < len(objetos_crudos) - 1:
                    objetos_str.append(s + '}') # Se añade la llave de cierre perdida.
                else:
                    objetos_str.append(s) # El último fragmento ya está completo.

            for obj_str in objetos_str:
                obj_str = obj_str.strip('{} \n') # Limpiar espacios, saltos de línea y llaves.
                partes = obj_str.split(',')
                stat = {}
                for parte in partes:
                    kv = parte.split(':', 1)
                    if len(kv) == 2:
                        clave = kv[0].strip().strip('"')
                        valor_str = kv[1].strip()
                        if clave == 'nombre':
                            stat[clave] = valor_str.strip('"').replace('\\"', '"')
                        elif clave in ('vidas', 'tiempo_ms'):
                            stat[clave] = int(valor_str)
                if all(k in stat for k in ['nombre', 'vidas', 'tiempo_ms']):
                    estadisticas.append(stat)
    except FileNotFoundError:
        return []
    except (ValueError, IndexError) as e:
        print(f"Error al parsear manualmente el archivo de estadísticas: {e}")
        return []
    return estadisticas

def mostrar_estadisticas(ventana, estadisticas):
    """
    Muestra la tabla de clasificación en la pantalla.
    """
    fuente_titulo, fuente_header, fuente_filas = recursos.obtener_fuente(60), recursos.obtener_fuente(35), recursos.obtener_fuente(30)
    color_texto, centro_x, pos_y = recursos.BLANCO, ventana.get_rect().centerx, 100
    ventana.blit(fuente_titulo.render("Clasificación", True, color_texto), fuente_titulo.render("Clasificación", True, color_texto).get_rect(centerx=centro_x, top=pos_y)); pos_y += 100
    pos_x_nombre, pos_x_vidas, pos_x_tiempo = centro_x - 300, centro_x, centro_x + 300
    for texto, pos_x in {"Nombre": pos_x_nombre, "Vidas": pos_x_vidas, "Tiempo": pos_x_tiempo}.items():
        ventana.blit(fuente_header.render(texto, True, color_texto), fuente_header.render(texto, True, color_texto).get_rect(centerx=pos_x, top=pos_y))
    pos_y += 60; pygame.draw.line(ventana, color_texto, (centro_x - 400, pos_y), (centro_x + 400, pos_y), 2); pos_y += 20
    for puntaje in estadisticas[:10]:
        tiempo_formateado = f"{(puntaje['tiempo_ms'] // 1000) // 60:02}:{(puntaje['tiempo_ms'] // 1000) % 60:02}"
        for texto, pos_x in {str(puntaje['nombre']): pos_x_nombre, str(puntaje['vidas']): pos_x_vidas, tiempo_formateado: pos_x_tiempo}.items():
            ventana.blit(fuente_filas.render(texto, True, color_texto), fuente_filas.render(texto, True, color_texto).get_rect(centerx=pos_x, top=pos_y))
        pos_y += 40
