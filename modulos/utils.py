def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicitar un numero entero y capturar el ValueError si el usuario introduce letras o deja espacios vacios, seguir con el bucle
    hasta que el usuario introduzca un entero dentro del rango minimo/maximo.
    """
    verdadero = False
    while not verdadero:
        try:
            entero = int(input(mensaje))
            if entero <= maximo and entero >= minimo: 
                verdadero = True
            else:
                print(f"Introducir un numero valido permitido entre {minimo} y {maximo}") 
        except ValueError:
            print("Solo se aceptan numeros :D")
    return entero

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    """"
    Leer una cadena de texto limpiando espacios externos y pasándola a minúsculas. si "permitir vacio es falso", repite la peticion si la 
    cadena queda vacía, si se proporciona "opciones_validas" verifica que pertezca a la lista.
    """
    verdadero = False
    while not verdadero:
        texto = (input(mensaje).strip().lower())
        if texto == "" and not permitir_vacio: 
            print("Por favor inserte el texto :D")
        elif texto != "" and opciones_validas is not None and texto not in opciones_validas:
            print(f"Estas son tus opciones: {opciones_validas}")
        else:
            verdadero = True
    return texto            
        






def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    pass







def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    pass



if __name__ == "__main__":
    probar = leer_entero("introduce un numero: ",1,10)
    print(probar)