#3.1

'''
1)
paliwo = 100
paliwo_zuzyte_na_s = 10
czas = 0


while paliwo > 0:
if paliwo
    print(f"{czas} s, ilość paliwa: {paliwo} l")
    paliwo -= paliwo_zuzyte_na_s
    czas += 1

print("Koniec lotu.")
'''

'''
2)
liczba = 2
znalezione = []

while True:
    dzielnik = 2
    jest_pierwsza = True

    while dzielnik * dzielnik <= liczba:
        if liczba % dzielnik == 0:
            jest_pierwsza = False
            break
        dzielnik += 1

    if jest_pierwsza:
        znalezione.append(str(liczba))
        if len(znalezione) == 10:
            break

    liczba += 1

print(",".join(znalezione))
'''

'''
3)
ulice = ["Jagodowa", "Lipowa", "Kwiatowa", "Kasztanowa", "Polna"]
for ulica in ulice:
    for blok in range(1,6):
        for lokal in range(1,11):
            print(f"ul. {ulica}. {blok} / {lokal}")
'''

'''
5)
liczby = list(range(80, -1, -4))
print(liczby)
'''

'''
6)
while True:
    liczba = int(input("Podaj liczbę całkowitą: "))
    if liczba <0:
        break
'''


3.2

'''
1)
Moja_lista=[1, 17, 3, 5, 3, 4, 86, 90, 2, 21]
print(Moja_lista[0])
print(Moja_lista[-1])
print(len(Moja_lista))
print(max(Moja_lista))
print(min(Moja_lista))
print(sum(Moja_lista))
print(sorted(Moja_lista))
Moja_lista.append(6)
print(Moja_lista)
Moja_lista.insert(2, 5)
print(Moja_lista)
print(Moja_lista.pop())
Moja_lista.reverse()
print(Moja_lista)
print(Moja_lista[:4])
print(Moja_lista[2:])
print(Moja_lista[2:8:2])
print(Moja_lista[::-1])
'''

'''
2)
imiona = ["Damian", "Jan", "Adam", "Jacek"]
print("lista imion na początku", imiona)

print(sorted(imiona))


imiona.append("Marek")
imiona.append("Ewa")
print(imiona)

ostatnia_osoba = imiona.pop()
print(ostatnia_osoba)
print(imiona)


imiona.insert(2, "Tomek")
print(imiona)

imiona.reverse()
zdublowana_lista = imiona * 2
print(zdublowana_lista)
'''

'''
3)
imie=input("Podaj imie: ")
print("Witaj", imie)
wiek=input("Podaj wiek: ")
print("Twój wiek to", wiek)

nazwisko=input("Podaj swoje nazwisko: ")
inicjaly = imie[0].upper() + "." + nazwisko[0].upper() + "."
print("Inicjały:", inicjaly)

tekst = input("Podaj dowolny tekst (łańcuch): ")
print(tekst * 5)

lancuch1 = input("Podaj pierwszy łańcuch: ")
lancuch2 = input("Podaj drugi łańcuch: ")
lancuch3 = lancuch1 + lancuch2
print("Połączony łańcuch:", lancuch3)

s1 = input("Podaj pierwszy łańcuch: ")
s2 = input("Podaj drugi łańcuch: ")
srodek1 = len(s1) // 2
srodek2 = len(s2) // 2
polowa1 = s1[:srodek1]
polowa2 = s2[srodek2:]
s3 = polowa1 + polowa2

print("Wynik połączenia połów:", s3)
'''

'''
5)
krotka = (1, 2, 3, 4)
print(krotka)
'''

'''
6)
owoce = ('jabłko', 'banan', 'gruszka', 'banan', 'banan', 'malina')
liczba_bananow = owoce.count('banan')
print(liczba_bananow)
'''

'''
7)
moja_krotka = (10, 2, 6, 6, 9, 13, 0, 1)
pomocnicza_lista = list(moja_krotka)
pomocnicza_lista.sort()
moja_krotka_posortowana = tuple(pomocnicza_lista)
print(moja_krotka_posortowana)
'''

'''
8)
stopnie = ("Szeregowy", "Kapral", "Sierżancie", "Porucznik", "Kapitan"," Major", "Pułkownik")

ilość_stopni = len(stopnie)

Major_index = stopnie.index("Major")

Pułkownik_wstepowanie = "Pułkownik" in stopnie

print(ilość_stopni)
print(Major_index)
print(Pułkownik_wstepowanie)
'''

'''
9)
zakupy = {"chleb": 4.50, "mleko": 3.80, "jajka": 9.99, "ser żółty": 14.50}

print("Lista zakupów:", zakupy)

suma_wydatkow = sum(zakupy.values())
print("Suma wydatków:", suma_wydatkow)
'''
