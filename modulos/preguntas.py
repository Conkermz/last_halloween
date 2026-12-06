"""
preguntas sobre la historia
"""
import random
from modulos.utils import leer_texto
from modulos.puzles import verificar_palabra_clave

PREGUNTAS = [
    {"pregunta": "¿Cómo se llamaba la hija de Lucian?", "respuesta": "elisabeth"},
    {"pregunta": "¿Cómo se llamaba su esposa?", "respuesta": "clara"},
    {"pregunta": "¿Cómo se llamaba la cocinera?", "respuesta": "marta"},
    {"pregunta": "¿Cómo se llamaba el hermano de Lucian?", "respuesta": "anselm"},
    {"pregunta": "¿Qué apellido tenía el doctor que visitaba a Elisabeth?", "respuesta": "vidal"},
    {"pregunta": "¿Qué animal, decía Elisabeth, solo cambia de sitio y no muere?", "respuesta": "cuervo"},
]

def hacer_pregunta(pendientes: list) -> bool:
    """
    Hace una pregunta al azar de la lista "pendientes"
    si acierta se retira de la lista, devuelve true si es acierto y False si no.
    """
    pregunta = random.choice(pendientes)
    intento = leer_texto(pregunta["pregunta: "] + " ")
    acierto = verificar_palabra_clave(intento, pregunta["respuesta: "])
    if acierto:
        pendientes.remove(pregunta)
    return acierto