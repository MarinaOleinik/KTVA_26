#Väljastame paaritud arvud kuni 30.
# while tingimusega
print("Väljastame paaritud arvud kuni 30.")
arv = 1
while arv<=30: #1,2, 3, ...,30
    if arv%2==0:
        arv += 1
        continue
    else:
        print(arv)
    arv += 1
arv=1
while arv<=30:
    if arv%2==1:
        print(arv)
    arv += 1
# while ilma tingimuseta, lõpmatu tsükkel
arv=1 
while True:
    if arv%2==1:
        print(arv)
    arv += 1
    if arv>30: break
# for tsükliga
for arv in range(1,31):
    if arv%2==1:
        print(arv)
for arv in range(1,31,2):
    print(arv)