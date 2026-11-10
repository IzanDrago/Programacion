raza = input("Es vosté Interiá (I) o Stringeriá (S)?: ")

if raza == "S":
    dia = input("Introdueix un dia de la setmana: ")
    if dia == "Dilluns":
        print("Día de la setmana:", dia)
        print("Traducció: 1")
    elif dia == "Dimarts":
        print("Día de la setmana:", dia)
        print("Traducció: 2")
    elif dia == "Dimecres":
        print("Día de la setmana:", dia)
        print("Traducció: 3")
    elif dia == "Dijous":
        print("Día de la setmana:", dia)
        print("Traducció: 4")
    elif dia == "Divendres":
        print("Día de la setmana:", dia)
        print("Traducció: 5")
    elif dia == "Dissabte":
        print("Día de la setmana:", dia)
        print("Traducció: 6")
    elif dia == "Diumenge":
        print("Día de la setmana:", dia)
        print("Traducció: 7")
    else:
        print("Dia no vàlid")

elif raza == "I":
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

else:
    print("Opció no vàlida")