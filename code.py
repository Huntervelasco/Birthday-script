name = input("Dime tu nombre: ")
bdd = int(input("dime el dia que naciste: "))
bdm = input("dime el mes en que naciste: ")

date_day = 27
date_month = "Abril"

if bdd == date_day and bdm == date_month:
    print(f"Felicidades! es tu cumpleaños {name}, hoy {date_day} de {date_month}")
