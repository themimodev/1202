# index: 0   1   2   3   4   5
ertekek=[3, -5, 21, 125, 0, -9]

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
print()

print("össz érték: ", end="")
#számolás
osszeg=0
i=0
while i<len(ertekek):
    osszeg+=ertekek[i]
    i += 1
print(osszeg)

atlag=osszeg/len(ertekek)
print(f"átlag: {osszeg/len(ertekek)}")
print(atlag)

print(f"átlag feletti értékek száma: ", end="")
db=0
i=0
while i<len(ertekek):
    if ertekek[i]>atlag:
        db+=1
    i+=1
print(f"{db} darab")

print("legnagyobb elem: ", end="")
i=1
max=0
while i<len(ertekek):
    aktualisErtek=ertekek[i]
    if aktualisErtek>ertekek[max]:
        max=i
    i+=1
print(f"értéke: {ertekek[max]}, helye {max}. index")













