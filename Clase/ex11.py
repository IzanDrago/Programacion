OPERAR = input("Introdueix operació a realitzar (+,-,*,/):")
NumA = float(input("Introdueix el primer nº:"))
NumB = float(input("Introdueix el segon nº:"))

if OPERAR == "+":
    print(NumA," + ", NumB, "=", NumA + NumB)
elif OPERAR == "-":
    print(NumA," - ", NumB, "=", NumA - NumB)
elif OPERAR == "*":
    print(NumA," * ", NumB, "=", NumA * NumB)
elif OPERAR == "/":
    print(NumA," / ", NumB, "=", NumA / NumB)
else:
    print("Operació no vàlida")