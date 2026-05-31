#bool
#typ prosty/prymitywny
#
# prawda=True
# falsz=False
# # bool mogę uzyskać z wyniku metody
# a="abc"
# sprawdz1=a.isnumeric()
# sprawdz2=a.islower()
# print(sprawdz2)

# bool mogę uzyskać z operatorów logicznych

# x=7>4 #większe od
# y=8<4 #mniejsze od
# z=10>=10 #większe bądź równe
# h=10<=12 #mniejsze bądź róne
# rowne="abc"=="abc" #porównanie podwójny znak równości
# # print(rowne)

# a=1
# #blok kodu if odpali sie tylko wtedy, gdy warunek kodu jest spełniony
#
# if a>=10:
#     print("zgadza się")
#     print("kolejna operacja")
#     print("jeszcze jedna")
# else:
#     print("liczba jest za mała")

# typ_konta="mod"
# if typ_konta == "admin":
#     print("Witaj w panelu")
# elif typ_konta == "mod":
#     print("Witaj moderatorze")
# elif typ_konta == "klient":
#     print("witaj klient")
# else:
#     print("nie rozpoznano")

# koszyk=98.00
# kod="ABC2026"
# kraj="PL"
# # if koszyk>=200 and kod == "ABC2006" and kraj=="PL":
# #     koszyk*=0.9
# #     print(f"Uzyskałeś rabat!!. Do zapłaty {koszyk} zł")
# # else:
# #     print("Nie udało się uzyskać rabatu")
#
# if koszyk>150 or kod=="ABC2026":
#     print("uzyskano rabat")
# else:
#     print("brak rabatu")
#
# login="admin123"
# dzien="sobota"
# aktualizacja=True
#
# if login=="admin123" and (dzien == "sobota" or aktualizacja):
#     print("można przeprowadzić update")

#skrótowy zapis
#fałszywe #prawdziwe
# user_role="zwykłe konto"
# is_logged=True
# if user_role == "admin" and is_logged:
#     print("Witaj w panelu admina")
    # jeśli zmienna is_logged ma wartość
    #którą mogę przekonwertowaćna True
    # if is_logged:
    #     print("jesteś zalogowany")


    # Do prawdy: -99...999, "...", [...], {...},(...),
    # Do fałszy: 0, "", None, [], {},(),

# konwersje=bool(None)
# print(konwersje)

# email=None
# #logowanie...
# email="jan@gmail.com"
# if email:
#     inicjaly=email[0].upper()
#     print(inicjaly)

# zalogowany=False
# wiadomosc="Witaj w apce" if zalogowany else "Musisz sie zalogowac"
# print(wiadomosc)



#NAJWAŻNIEJSZE RZECZY
#zmienne
#typy danych (string i int/float)
# instrukcje warunkowe: if...else


#przerabiamy to na match w (instrukcja match)
# user_role = "Modeator"
# is_logged = True
#
# if is_logged and user_role == "ADMIN":
#     print("Witaj w panelu admina")
# elif is_logged and user_role == "Moderator":
#     print("Witaj w panelu moderatora")
# elif is_logged and user_role == "Użytkownik":
#     print("Witaj w panelu użytkownika")
# else:
#     print("błąd logowania")

#instrukcja match
# match(user_role):
#     case "ADMIN" | "A": #or
#         print("witaj adminie")
#     case "MOD":
#         print("witaj w panelu koderatora")
#     case "USER":
#         print("Panel klienta")
#     case _:
#         print("wystąpił błąd")
#
# from datetime import datetime
#
# month=datetime.now().month
# miesiac = None
# match(month):
#     case 1:
#         miesiac="Styczeń"
#     case 5:
#         miesiac = "Maj"
#     case 12:
#         miesiac = "Grudzień"
#     case _:
#         miesiac = "Brak"
#
# print(miesiac)

#TRY...EXCEPT (except wyłapuje błąd ktrytyczny i powoduje dalszy bieg printa, bez tego zatrzymuje sie na nim i nie próbuje dalej)


# print("aplikacja działa 1")
# print("aplikacja działa 2")
# try:
#     print("try 1")
#     print("try 2")
#     print(zmienna)
#     print("try 3")
# except:
#     print("złapałem bląd")
# finally:
#     print("operacja zakończona")
# print("aplikacja działa 3")

# try:
#     print(zmienna)
# except Exception as e:
#     print("Skontaktuj sie z administratorem")
#     print(e)


# x=input("Podaj liczbę")
# #ktoś może dzielić przez 0, może podac coś co nie jest liczbą, ktoś może nic nie wpisać,
# try:
#     dzialanie = 100/float(x)
#     if float(x)==7:
#         raise NameError("test")
#     print(dzialanie)
# except ZeroDivisionError as e:
#     print("Nie możesz dzielić przez 0")
#     print(e)
# except ValueError as e:
#     print("Musisz podać liczbę")
#     print(e)
# except NameError as e:
#     print("Mój własny błąd, nie można podac 7")
# except Exception as e:
#     print("Wystąpił błąd")
#     print(e)



#negacje?


