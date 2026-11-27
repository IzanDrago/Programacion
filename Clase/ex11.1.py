OPERAR = input("Introdueix operació a realitzar (+,-,*,/):")
if OPERAR not in ["+", "-", "*", "/"]:
    print("Operació no vàlida")
else:
    NumA = float(input("Introudeix el primer nº:"))
    if NumA >= 0 or NumA <= 0:
        NumB = float(input("Introudeix el segon nº:"))
        if NumB >= 0 or NumB <= 0:
            if OPERAR == "+":
                print(NumA," + ", NumB, "=", NumA + NumB)
            elif OPERAR == "-":
                print(NumA," - ", NumB, "=", NumA - NumB)
            elif OPERAR == "*":
                print(NumA," * ", NumB, "=", NumA * NumB)
            elif OPERAR == "/":
                print(NumA," / ", NumB, "=", NumA / NumB)
            else:
                print("El valor del segon número no és vàlid")
    else:
        print("El primer valor no és un nombre vàlid")
    