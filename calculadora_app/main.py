import auxiliar as main


switch_menu = {
    '1': main.ope_y_calcula,
    '2': main.salir
}

while True:
    main.Visualmenu()
    opciones = input("Seleccione una opción: ")

    try:
        # entra al diccionario 
        switch_menu[opciones]()  # se ejecuta la función asociada
    except KeyError:
        print("Opción no valida.\n")


