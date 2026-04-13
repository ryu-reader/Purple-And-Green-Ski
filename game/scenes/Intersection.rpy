label intersection_menu:

    scene p

    menu:
        "Walk across the bridge.":
            "You walk calmly across the bridge, ignoring any stupid urge to"
            "Jump into the river, and with that you arrive at the small town"
            "Of Jkdooandoemf, a nice name for a town"
            
            "The town has a decent number of people and buildings; in fact, they are constructing even more—and larger—buildings"
            "So that it may eventually become a city."
            "...small"
            "—But that’s another story. The point is, you have to get home no matter what."
            "Now... where was your house again?"

        "Jump into the river (for some reason).":
            scene rio
            "For some reason no one understands, you decide to jump into the river"
            "Knowing or assuming that you wouldn't survive the fall"
            "And indeed, that's what happened. What on earth were you thinking?"
            "END"
            return

label repeat_intersection:
    $RouteDefineTown = None

    scene t

    show screen navTown

    "Choose a route"

    while RouteDefineTown == None:
        "Choose a route"
        $renpy.pause(0.1, hard=True)  # bloquea hasta que se haga clic