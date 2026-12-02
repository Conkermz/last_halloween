"""
Vamos a crear un diccionario con la informacion de los ARQUETIPOS 
"""
ARQUETIPOS = {"detective": {"vida_max": 110,"cordura_max": 90,"inventario": ["linterna", "cuaderno"],},
    "ocultista": {"vida_max": 85,"cordura_max": 120,"inventario": ["amuleto", "vela_negra"],},
    "medico": {"vida_max": 100,"cordura_max": 100,"inventario": ["botiquin", "bisturi"],},
}


def calcular_estado_mental(cordura: int, vida: int) -> str:
    """
    Calcular el estado mental del jugador mendiante el nivel de cordura y la cantida de vida
    """
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    elif  cordura <50 and vida <30 or cordura < 35:
        return "PARANOICO"
    elif cordura <70 or vida <45:
        return "INQUIETO"
    else:
        return "ESTABLE"
    

def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
    """
    funcion para crear al jugador, definir sus estadisticas y definir el "detective"
    """
    if arquetipo not in ARQUETIPOS:
        arquetipo = "detective"
    jugador = ARQUETIPOS[arquetipo]

    personaje = {"nombre": nombre, "arquetipo": arquetipo, "vida": jugador["vida_max"], "vida_max": jugador["vida_max"], "cordura": jugador["cordura_max"], 
    "cordura_max": jugador["cordura_max"], "estado_mental": (calcular_estado_mental(jugador["cordura_max"],jugador["vida_max"])), "inventario": list(jugador["inventario"]), 
    "turno": 1, "reliquias": 0, "habitacion_actual": "vestibulo"
    }
    return personaje


def modificar_vida(jugador: dict, cantidad: int) -> int:
    """
    Sumar o restar la vida del jugador sin que sea < 0 o > "vida Max", tambien actualizar su estado mental y devolver el nuevo valor
    """
    jugador["vida"] += cantidad
    if jugador["vida"] < 0:
        jugador["vida"] = 0
    if jugador["vida"] > jugador["vida_max"]:
        jugador["vida"] = jugador["vida_max"]
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"],jugador["vida"])
    return jugador["vida"]
    
   
