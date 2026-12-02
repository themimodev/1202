def osszeadasKiirasa(a, b):
    print(a+b)

osszeadasKiirasa(20, 10)
osszeadasKiirasa(254, 1124)
osszeadasKiirasa(-741, 4984)

"""gyári metódusok visszatérési értéke, azaz return"""
# szam= random,randint(10) x a 10 a paraméter
# nev =inout("mi a neved: ") # a kérdés aparaméter, a beírt értéket visszakapjuk

def osszeadasKiszamolasa():
    return a+b

def dupla(szam):
    return szam*2

osszeg=osszeadasKiszamolasa(2,7)
print(f"2+7={osszeg}")

szam1=153
szam2=102
osszeg=osszeadasKiszamolasa(szam1, szam2)
print(f"{szam1}+{szam2}={osszeg}")

duplaOsszeg=dupla(osszeg)
pront(f"duplaösszeg={duplaOsszeg}")