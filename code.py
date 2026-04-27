



import datetime

meses = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
    "septiembre", "octubre", "noviembre", "diciembre"
]





def datos():


    name = input("Dime tu nombre: ")
    if not name:
        print("Respuesta invalida")
        return

    bdd = input("dime el dia que naciste: ")
    try:
        bdd =int(bdd)
        if bdd < 1 or bdd > 31:
            print("respuesta invalida")
            return
    except ValueError:
        print("Respuesta invalida")
        return

    bdm = input("dime el mes en que naciste: ").strip().lower()
    if bdm not in meses:
        print("No existe ese mes")
        return


    mes_ac_num = datetime.datetime.now().month
    mes_ac = meses[mes_ac_num -1]

    dia_ac = datetime.datetime.now().day
    if bdd == dia_ac and bdm == mes_ac:
        print(f"Felicidades! es tu cumpleaños {name}, hoy {dia_ac} de {mes_ac}")
    else:
        print("No es tu cumpleaños todavia :c")




datos()
