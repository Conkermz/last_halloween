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