import random

ertekek=[]


def listaFeltoltese():
    i = 0
    while i < 7:
        ertekek.append(random.randint(-25, 25))
        i += 1


def listaMegjelenitese():
    i=0
    while i<len(ertekek):
        print(ertekek[i], end=" ")
        i+=1
    print()

    i=0
    while i<len(ertekek):
        adat=ertekek[i]
        print(f"|{i+1}| = {adat}")
        i+=1


def listaErtekenekOsszege():
    print("össz érték: ", end="")
    # számolás
    osszeg = 0
    i = 0
    while i < len(ertekek):
        osszeg += ertekek[i]
        i += 1
    print(osszeg)


def atlag(osszeg):
    atlag = osszeg / len(ertekek)
    print(f"átlag: {osszeg / len(ertekek)}")
    print(atlag)


def listaAtlagFeletti(atlag):
    print(f"átlag feletti értékek száma: ", end="")
    db = 0
    i = 0
    while i < len(ertekek):
        if ertekek[i] > atlag:
            db += 1
        i += 1
    print(f"{db} darab")


def listaLegnagyobb():
    print("legnagyobb elem: ", end="")
    i = 1
    max = 0
    while i < len(ertekek):
        aktualisErtek = ertekek[i]
        if aktualisErtek > ertekek[max]:
            max = i
        i += 1
    print(f"értéke: {ertekek[max]}, helye {max}. index")


listaFeltoltese()
listaMegjelenitese()
listaErtekenekOsszege()
atlag(200)
listaAtlagFeletti(3)
listaLegnagyobb()






