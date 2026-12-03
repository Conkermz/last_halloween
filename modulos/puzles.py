def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    Calcular la hora en un relojo de 12h, tras sumar horas_a_sumar
    """
    hora_a_sumar = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_a_sumar


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    pass


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """
    Comprobar si el intento coincide con la solucion, se tiene que ignorar mayusculas y espacios
    """
    intento = intento.strip().lower()
    solucion = solucion.strip().lower()
    return solucion == intento


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    limpiar la opcion_selecionda y regresar un true si esta dentro de opcines_seguras
    """
    opcion_elegida = opcion_elegida.strip().lower()
    desactivar = False
    if opcion_elegida in opciones_seguras:
        desactivar = True
    return desactivar   