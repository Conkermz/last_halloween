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


DIARIOS = {
    1: """Biblioteca, 14 de marzo de 1923

El doctor Vidal ha vuelto a negar con la cabeza en el pasillo. Cree que no lo oigo. A Elisabeth le quedan dos inviernos, quizá menos.

Anoche la oí toser desde mi despacho. Tiene nueve años y ya habla de la muerte con la calma de quien se ha resignado. Dice que los cuervos no mueren, que solo cambian de sitio. Yo la miré y le prometí que a ella le pasaría lo mismo. No sé si mentí.

Esta casa lleva demasiado tiempo callada. A veces creo que escucha.

Mañana bajaré al sótano a abrir los libros que mi abuelo quiso quemar. No me importa lo que cueste.""",
    2: """Botica, 2 de julio de 1923

Los libros de mi abuelo no hablan de curar. Hablan de intercambiar. Cada página repite lo mismo con distinta letra: nada se crea, nada se pierde, solo se traslada.

He dejado de dormir en mi cama. Duermo aquí, entre los frascos, porque arriba el reloj del vestíbulo marca la misma hora desde hace semanas y nadie lo ha tocado.

Ayer hice el primer ensayo con una paloma. Respiró de nuevo. Cuando la solté, no voló. Se quedó mirándome, quieta, y no parpadeó en toda la tarde.

No se lo he contado a Marta, la cocinera. Esta mañana ha dejado de ponerme cubierto en la mesa. Dice que no sabía que yo seguía en la casa.""",
    3: """Sótano, 1 de noviembre de 1923

Anoche hice el intercambio. Ofrecí lo que el libro llama «un recuerdo con peso»: el más querido que tuviera. Pensé que sería fácil elegir.

Elisabeth ha dormido hasta el mediodía sin toser. Por primera vez en meses tiene color en la cara. He llorado en el pasillo como un idiota.

Pero esta mañana, al buscar el retrato de mi esposa para enseñárselo, he comprendido lo que di. Sé que se llamaba Clara. Sé que la quise. No recuerdo su cara. He mirado el retrato un cuarto de hora y es la de una desconocida.

Y hay algo más. Elisabeth me ha sonreído desde la cama y ha dicho: «Ya no hace falta que lo repitas, papá. Ya lo sé todo». Yo no le había dicho nada.

La tos ha vuelto a la tarde. Y esta vez, cuando tose, la casa tose con ella.""",
    4: """Capilla, 12 de septiembre de 1924

Ya sé lo que pide el ritual completo. Lo he leído tres veces para estar seguro de que no me engañaba.

Una noche: la de Todos los Santos, cuando el velo es más fino y los muertos escuchan. Una hora: la medianoche, ni un minuto antes. Y un pago.

El pago no puede ser un recuerdo, como la otra vez. Pide sangre de mi sangre, pero no la mía: la mía ya está vacía, la he gastado en recuerdos que no recupero. Tiene que ser sangre que descienda de mí y que vuelva sola a esta casa, por su propio pie.

He guardado el colgante de Clara en la botica, en el último cajón. Es lo único que la casa no ha querido tocar. Servirá de ancla, de puente, de lo que haga falta.

Marta se marchó el mes pasado. No me atreví a decirle que ya no recordaba su nombre cuando la vi irse.

Dejo escrito aquí lo que el libro callaba: quien cruce la puerta esa noche no podrá salir sin que algo se quede en su lugar.""",
    5: """Desván, 31 de octubre de 1924, antes del anochecer

A quien lea esto: sé que vendrás. No sé cuándo, pero vendrás. El notario recibirá mi carta, la casa se encargará del resto, y tú llegarás creyendo que has heredado algo.

No te heredo una casa. Te heredo una deuda.

Tu sangre viene de mi hermano Anselm, que huyó de aquí a los veinte años y nunca miró atrás. Fue el único que entendió lo que se escondía en estos muros. Ahora sé que era el listo.

Elisabeth murió esta primavera. Lo escribo por primera vez y la mano se me resiste. Lo que sube y baja las escaleras desde entonces tiene su voz y sus gestos, y sabe cosas que ella no podía saber. Ya no sé si debo traerla de vuelta o dejarla marchar.

Esta noche haré lo que pueda con lo que me queda. Pero si estás leyendo esto, es que no bastó.

Tienes dos caminos. Puedes terminar mi obra: el altar de la capilla, el colgante de Clara, tu sangre. Algo volverá. Algo se quedará. O puedes cerrar el velo con el colgante en el sótano y dejar que esto termine conmigo.

No te pido perdón. Te pido que, hagas lo que hagas, lo hagas sabiendo la verdad.""",
}


def mostrar_sala(nombre_sala: str) -> None:
    """
    Mostrar el nombre de la sala y su descripcion indicada
    """
    print("\n" + "-" * 50)
    print(nombre_sala.upper().replace("_"," "))
    print(DESCRIPCIONES[nombre_sala])


def mostrar_diario(numero: int) -> None:
    """
    Muestra el texto del diario indicado
    """
    if numero in DIARIOS:
        print(f"\n--- DIARIO DE LUCIAN HOLLENBECK ({numero}/5) ---")
        print(DIARIOS[numero])
    else:
        print("Ese diario no existe.")


def ofrecer_diario(jugador: dict, numero: int) -> None:
    """
    Preguntar al usuario si desea leer el diario y lo apunta como leido.
    """ 
    leidos = jugador.setdefault("diarios_leidos",[])
    if numero in leidos:
        print("Ya has leido este diario.")
    else:
        respuesta = leer_texto("Hay un diario aqui. Quieres leerlo? (si/no): ", ["si", "no"])
        if respuesta == "si":
            mostrar_diario(numero)
            leidos.append(numero)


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
    ofrecer_diario(jugador, 1)
    destino = leer_texto("Has entrado a la biblioteca.¿Quieres cruzar la puerta hacia botica o sotano?, Si deseas puedes volver a la sala anterior ",
    ["botica","sotano","vestibulo"])
    return destino


def escena_botica(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso botica.
    """
    jugador["turno"] += 1
    mostrar_sala("botica")
    ofrecer_diario(jugador, 2)
    destino = leer_texto("Has entrado en la botica,¿Quierees cruzar la puerta hacia el desvan_ritual o la capilla?, Si deseas puedes volver a la sala anterior.: ",
    ["desvan_ritual","capilla","biblioteca"])
    return destino


def escena_sotano(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso sotano.
    """
    jugador["turno"] += 1
    mostrar_sala("sotano")
    ofrecer_diario(jugador, 3)
    destino = leer_texto("Has entrado en el sotano, Solo puedes volver a las salas anteriores: ",
    ["capilla","biblioteca"])
    return destino


def escena_capilla(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso capilla.
    """
    jugador["turno"] += 1
    mostrar_sala("capilla")
    ofrecer_diario(jugador, 4)
    destino = leer_texto("Has entrado en la capilla. Puedes ir a botica, sotano o desvan_ritual: ",
    ["botica", "sotano", "desvan_ritual"])
    return destino


def escena_desvan_ritual(jugador: dict) -> str:
    """
    sumar los turnos del jugador y confirmar en que escenario se encuentra, en este caso desvan ritual.
    """
    jugador["turno"] += 1
    mostrar_sala("desvan_ritual")
    ofrecer_diario(jugador, 5)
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
