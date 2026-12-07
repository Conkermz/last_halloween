from modulos.utils import leer_texto

escenario =  ["vestibulo","biblioteca","botica",
"sotano", "capilla", "desvan_ritual"
]

DESCRIPCIONES = {
    "vestibulo": ("El cancel se ha cerrado a tus espaldas. La boira entra por las rendijas "
        "y se enrosca en tus tobillos. Un reloj de pared marca las doce menos cinco, "
        "y no avanza. Al fondo, una puerta doble da a la biblioteca."),
    "biblioteca": ("Estanterías hasta el techo, con los libros hinchados por la humedad. "
        "Sobre un atril hay un diario de tapas negras, abierto por una página. "
        "Quien lo dejó se detuvo a mitad de una frase."),
    "botica": ("Frascos de cristal alineados, con las etiquetas borradas. Huele a hierro y a cera quemada. "
        "Sobre la mesa hay una paloma inmóvil, con los ojos abiertos. No parpadea."),
    "sotano": ("Una escalera de piedra desciende hasta un cuarto sin ventanas. Hay una cama pequeña, "
        "vacía, y un círculo de tiza casi borrado en el suelo. Las sábanas conservan "
        "la forma de un cuerpo diminuto."),
    "capilla": ("Una capilla sin cruz. Donde debería estar, un cuervo de piedra con las alas abiertas. "
        "Los bancos miran hacia el altar, pero algunos están girados hacia ti."),
    "desvan_ritual": ("Bajo el techo inclinado, un círculo de símbolos ocupa todo el suelo. "
        "En el centro hay dos marcas de rodillas. Al fondo, una puerta pequeña "
        "de la que parece salir una canción infantil."),
}


def mostrar_sala(nombre_sala: str) -> None:
    """
    Mostrar el nombre de la sala y su descripcion indicada
    """
    print("\n" + "-" * 50)
    print(nombre_sala.upper().replace("_"," "))
    print(DESCRIPCIONES[nombre_sala])


def escena_vestibulo(jugador: dict) -> str:
    """
    Sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso vestibulo.
    """    
    jugador["turno"] += 1  
    mostrar_sala("vestibulo")
    destino = leer_texto("Te encuentras en el vestibulo.tienes que avanzar y cruzar hacia la biblioteca: ",["biblioteca"])
    return destino


def escena_biblioteca(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso biblioteca.
    """
    jugador["turno"] += 1
    mostrar_sala("biblioteca")
    destino = leer_texto("Has entrado a la biblioteca.¿Quieres cruzar la puerta hacia botica o sotano?, Si deseas puedes volver a la sala anterior ",
    ["botica","sotano","vestibulo"])
    return destino


def escena_botica(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso botica.
    """
    jugador["turno"] += 1
    mostrar_sala("botica")
    destino = leer_texto("Has entrado en la botica,¿Quierees cruzar la puerta hacia el desvan_ritual o la capilla?, Si deseas puedes volver a la sala anterior.: ",
    ["desvan_ritual","capilla","biblioteca"])
    return destino


def escena_sotano(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso sotano.
    """
    jugador["turno"] += 1
    mostrar_sala("sotano")
    destino = leer_texto("Has entrado en el sotano, Solo puedes volver a las salas anteriores: ",
    ["capilla","biblioteca"])
    return destino


def escena_capilla(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso capilla.
    """
    jugador["turno"] += 1
    mostrar_sala("capilla")
    destino = leer_texto("Has entrado en la capilla. Puedes ir a botica, sotano o desvan_ritual: ",
    ["botica", "sotano", "desvan_ritual"])
    return destino


def escena_desvan_ritual(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso desvan ritual.
    """
    jugador["turno"] += 1
    mostrar_sala("desvan_ritual")
    destino = leer_texto("Has entrado al Desvan ritual..., Tienes varias opciones: escapar, aceptar el pacto o volver a botica o capilla: ", 
    ["escapar","pacto","botica","capilla"])
    if destino == "escapar":
        destino = "victoria"                    
    return destino
  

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
