
# Tunni ülessanne

# While tingimusega
arv = 1
while arv <= 30:
    if arv % 2 == 0:
        arv += 1
        continue
    else:
        print(arv)
    arv += 1

arv = 1
while arv <= 30:
    if arv % 2 == 1:
        print(arv)
    arv += 1

# While True
arv = 1
while True:
    if arv % 2 == 1:
        print(arv)
    arv += 1
    if arv > 30:
        break

# For tsükkel
for arv in range(1, 31):
    if arv % 2 == 1:
        print(arv)

for arv in range(1, 31, 2):
    print(arv)


# Ülesanne 4. Väljasta arvude ruudud vahemikus 10 kuni 20.


# Korrutame iga arvu iseendaga.
for arv in range(10, 21):
    print(arv * arv)


# Ülesanne 8. Tollide ja sentimeetrite teisendustabel 1 kuni 20 tolli.


# 1 toll on 2.5cm .
for toll in range(1, 21):
    print(toll, "tolli =", toll * 2.5, "cm")


# Ülesanne 18. Väljasta arvud 20 kuni 50, mis jaguvad 3-ga, aga ei jagu 5-ga.


# Kontrollime arvu jaguvust.
for arv in range(20, 51):
    if arv % 3 == 0 and arv % 5 != 0:
        print(arv)


# Ülesanne 22. Leia 17-ga jaguvate arvude summa vahemikus 100 kuni 200.


summa = 0

# Liidame summale ainult 17-ga jaguvad arvud.
for arv in range(100, 201):
    if arv % 17 == 0:
        summa += arv

print("Summa:", summa)


# Ülesanne 5. Leia N sisestatud arvu seast negatiivsete arvude summa.



try:
    n = int(input("Mitu arvu sisestad? "))
    summa = 0

    if n > 0:
        # Küsime kasutajalt n arvu.
        for i in range(n):
            arv = float(input("Sisesta arv: "))

            # Liidame ainult negatiivsed arvud.
            if arv < 0:
                summa += arv

        print("Negatiivsete arvude summa:", summa)
    else:
        print("Arvude kogus peab olema positiivne.")

except ValueError:
    print("Vigane sisend!")


# Lisaülesanne. Ülesanne 4 kolme erineva tsükliga.


# For
for arv in range(10, 21):
    print(arv * arv)

# While
arv = 10
while arv <= 20:
    print(arv * arv)
    arv += 1

# While True
arv = 10
while True:
    print(arv * arv)
    arv += 1
    if arv > 20:
        break

# For-tsükkel sobib kõige paremini, sest korduste arv on teada.