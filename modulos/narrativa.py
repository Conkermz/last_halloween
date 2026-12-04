from modulos.utils import leer_texto

escenario =  ["vestibulo","biblioteca","botica",
"sotano", "capilla", "desvan_ritual"
]

def elegir_sala(jugador: dict) -> str:
    destino = leer_texto("Elige a que sala deseas ir....: ", escenario)
    if destino == "vestibulo":
        sala = escena_vestibulo(jugador)
    elif destino == "bilioteca":
        sala = escena_biblioteca(jugador)
    elif destino == "botica":
        sala = escena_botica(jugador)
    elif destino == "sotano":
        sala = escena_sotano(jugador)
    elif destino == "capilla":
        sala = escena_capilla(jugador)
    else:
        sala = escena_desvan_ritual
    return sala


def escena_vestibulo(jugador: dict) -> str:
    jugador["turno"] += 1    
    destino = leer_texto("Te encuentras en el vestibulo.tienes que avanzar y cruzar hacia la biblioteca: ",["biblioteca"])
    return destino


def escena_biblioteca(jugador: dict) -> str:
    jugador["turno"] += 1
    destino = leer_texto("Has entrado a la biblioteca.¿Quieres cruzar la puerta hacia botica, sotano o volver al vestibulo?: ",["botica","sotano","vestibulo"])
    return destino


def escena_botica(jugador: dict) -> str:
    jugador["turno"] += 1
    destino = leer_texto("Has entrado en la botica,¿Quierees cruzar la puerta hacia el sotano o la capilla?, Si deseas puedes volver a la sala anterior.",
    ["sotano","capilla","biblioteca"])
    return destino


def escena_sotano(jugador: dict) -> str:
    jugador["turno"] += 1
    destino = leer_texto("Has entrado en el sotano,¿Quieres cruzar la puerta hacia la capilla o desvan ritual?, Si deseas puedes volver a la sala anterior.",
    ["capilla","desvan_ritual","biblioteca","botica"])
    return destino

def escena_capilla(jugador: dict) -> str:
    jugador["turno"] += 1
    destino = leer_texto("Has entrado en la capilla,¿Quieres cruzar la puerta hacia la sotano o desvan ritual?, si deseas puedes volver a la sala anterior",
    ["botica","sotano","desvan_ritual"])
    return destino

def escena_desvan_ritual(jugador: dict) -> str:
    jugador["turno"] += 1
    destino = leer_texto("Has entrado al Desvan ritual, solo puedes volver a las salas anteriores",["sotano","capilla"])


def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    """
    determina el final de la partida y revisa los finales en orden de prioridad, se duelve el codigo y la descripcion final.
    """
    if jugador["vida"] <= 0:
        codigo = "colapso_fisico"
        descripcion = "**Tienes un Colapso fisico**"
    elif jugador["vida"] > 0 and jugador["cordura"] <= 0:
        codigo = "locura_eterna"
        descripcion = "Has caido en la locura eterna"
    elif pacto_aceptado == True:
        codigo = "pacto_sombrio"
        descripcion ="Has realizado con exito el Pacto sombrio"
    elif escapo_con_exito and jugador["reliquias"] >= 2 and jugador["vida"] >= 50 and jugador["cordura"] >= 50:
        codigo = "victoria_legendaria"
        descripcion = "Has conseguido una Victoria legendaria"
    elif escapo_con_exito and jugador["reliquias"] >= 1: 
        codigo = "victoria_agonica"
        descripcion = "Has conseguido una victoria agonica"
    elif escapo_con_exito and jugador["reliquias"] == 0:
        codigo = "huida_cobarde"
        descripcion = "Has realizado una Huida cobarde :C"
    else:
        codigo = "atrapado_en_la_niebla"
        descripcion = "Te has quedado atrapado en la niebla :C"
    return (codigo,descripcion)
