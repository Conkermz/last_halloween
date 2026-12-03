import random

def crear_monstruo(tipo: str) -> dict:
    """
    Devuelve los tipos de monstruos, luego si el tipo no está dentro del bestiario, se genera un "cuervo sombrio", si está dentro del bestiario se
    genera el tipo de monstruo seleccionado. 
    """
    bestiario = {
        "cuervo_sombrio": {"vida": 40,"ataque_min": 6,"ataque_max": 12,"debilidad": "linterna","probabilidad_huida": 50}, 
        "espectro": {"vida": 55,"ataque_min": 8, "ataque_max": 16,"debilidad": "vela_negra","probabilidad_huida": 35},
        "doctor_plaga": {"vida": 75, "ataque_min": 12, "ataque_max": 20, "debilidad": "amuleto", "probabilidad_huida": 20},
        "dama_del_velo": {"vida": 95, "ataque_min": 15, "ataque_max": 25, "debilidad": "bisturi", "probabilidad_huida":10} 
        }
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
    monstruo = bestiario[tipo]
    return monstruo
    

def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    utilizar 2 dados de 6 caras para determinar el dano, si el jugador porta la debilidad del monstruo
    se suma +10 de dano critico al dano.
    """
    dano = random.randint(1,6) + random.randint(1,6)
    if dados_manuales is not None:
        dano = dados_manuales
    critico = False
    if monstruo["debilidad"] in jugador["inventario"]:
        dano = dano + 10
        critico = True
    return (dano,critico)

    
def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    calcular el daño del monstruo entre ataque_min y ataque:max, si se usa el dado_manual, se devuelve el daño
    """
    dano = random.randint(monstruo["ataque_min"],monstruo["ataque_max"])
    if dado_manual is not None:
        dano = dado_manual
    return dano
    

def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    pass