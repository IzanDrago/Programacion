horas = float(input("Cuantas horas has estado en la bici?:"))
agua = 0.5*horas
bebida = int(agua)
print("temps = ",horas," ----> litres = ", bebida)
if agua == 1:
    litres = " litre"
else:
    litres = " litres"
if horas == 1:
    hores = " hora"
else:
    hores = " hores"

print("com has estat ",horas,hores," fent exercici, has de beure ",bebida,litres," de líquid per mantenir-te en un bon nivell d'hidratació")