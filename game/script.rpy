# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:

define e = Character("Eileen")


label start:

    define pov = Character("[povname]")
    define e = Character(".......")

    $RouteDefine = None

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" or "bg room.jpg" para que se muestre aquí.

    scene nothing

    "You're in the middle of a field, it's night, your body aches, your mouth tastes awful"

    "And, no, it's not what it seems, that's what you want to believe."

    show screen nav

    "Choose a route"

    while RouteDefine == None:
        "Choose a route"
        $ renpy.pause(0.1, hard=True)  # bloquea hasta que se haga clic


    # Finaliza el juego:

    return