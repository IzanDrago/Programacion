dia_num = int(input("Introdueix un día de la setmana (1-7): "))
match dia_num:
    case 1:
        print("Día de la setmana: dilluns")
    case 2:
        print("Día de la setmana: dimarts")
    case 3:
        print("Día de la setmana: dimecres")
    case 4:
        print("Día de la setmana: dijous")
    case 5:
        print("Día de la setmana: divendres")
    case 6:
        print("Día de la setmana: dissabte")
    case 7:
        print("Día de la setmana: diumenge")
    case _:
        print("El día introduït no és vàlid.")
