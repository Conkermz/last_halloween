def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    """
    Calcular la hora en un relojo de 12h, tras sumar horas_a_sumar
    """
    hora_a_sumar = ((hora_actual - 1 + horas_a_sumar) % 12) + 1
    return hora_a_sumar


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    pass


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    """
    Comparar que intento sea igual a codigo_secreto y enviar un "EXACTO", si intento no es igual a codigo_secreto:
    si la diferencia es <= 15 enviar un "ARDIENTE_MAYOR" o "ADIENTE_MENOR"
    si la diferencia es >= 15 envuar un "FRIO_MAYOR" o "FRIO_MENOR" 
    """
    aviso = ""
    if intento == codigo_secreto:
        aviso = "EXACTO"

    if codigo_secreto > intento:
        resta = codigo_secreto - intento
    else:
        resta = intento - codigo_secreto

    if resta <= 15 and codigo_secreto > intento:
        aviso = "ARDIENDO_MAYOR"
    elif resta <= 15 and codigo_secreto < intento:
        aviso = "ARDIENDO_MENOR"
    elif resta >= 15 and codigo_secreto > intento:
        aviso = "FRIO_MAYOR"
    elif resta >= 15 and codigo_secreto < intento:
        aviso = "FRIO_MENOR"
    return aviso

    


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    """
    Comprobar si el intento coincide con la solucion, se tiene que ignorar mayusculas y espacios
    """
    intento = intento.strip().lower()
    solucion = solucion.strip().lower()
    return solucion == intento


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    """
    limpiar la opcion_selecionda y regresar un true si esta dentro de opciones_seguras
    """
    opcion_elegida = opcion_elegida.strip().lower()
    desactivar = False
    if opcion_elegida in opciones_seguras:
        desactivar = True
    return desactivar   