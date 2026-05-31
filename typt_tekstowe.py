#str(string)
#Typ prosty / prymitywny

miasto="Katowice"
nazwisko='Kowalski'

sprawdz_typ=type(nazwisko)
fraza="John's"

#Konkatancja
jezyk="Python"
typ_jezyka="backendowy"
zdanie=jezyk+" to populatny jezyk programowania"
zdanie2="Moj ulubiony jezyk to" +jezyk+" jest on"+typ_jezyka+"."
# print(zdanie2)
# f string - Python 3.10
zdanie3=f"Moj ulubiony język to {jezyk} jest on {typ_jezyka}."
# print(zdanie3)


film="haRRy poTTer"
duza_litera=film.upper()
tytul=film.title()
zastap_znaki=film.replace("R","_")
zastap_fraze=film.replace("Zakon Feniksa", "Czara Ognia")

policz=film.count("R")
policz_bez_czulosci_na_litery=film.lower().count("r")

# print(policz_bez_czulosci_na_litery)
# print(film)

akapit="To jest mój tekst"
pierwsza_litera=akapit[0]
ostatnia_litera=akapit[-1]
fragment=akapit[0:7]
rozpocznij_od=akapit[5::]

print(pierwsza_litera)
print(ostatnia_litera)
print(fragment)
print(rozpocznij_od)