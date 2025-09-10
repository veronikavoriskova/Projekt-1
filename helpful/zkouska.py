TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

pocet_textu = len(TEXTS)

# seznam uživatelů...typ slovník, přičemž vždy klíč je username, hodnoty jsou hesla
uzivatele = {"bob": "123",
             "ann": "pass123",
             "mike": "password123",
             "liz": "pass123"
             }

oddelovac = "-" * 40

# seznam uživatelských jmen k přihlášení
set_username = set(uzivatele.keys())

# vyžádání uživatelského jména a hesla
username = input("username: ")
password = input("password: ")

# ověření, zda se jedná o registrovaného uživatele
if username in uzivatele and password == uzivatele[username]:
    print(oddelovac, f"Welcome to the app, {username}",
          f"We have {str(pocet_textu)} texts to be analyzed.", oddelovac, sep="\n")

# výběr textu k analýze
    slovnik_textu = dict(enumerate(TEXTS, start=1))
    min_index = min(slovnik_textu.keys())
    max_index = max(slovnik_textu.keys())

    vyber_textu = input(f"Enter a number btw. {str(min_index)} and {str(max_index)} to select: ")

# ověření správnosti zadaného čísla textu

    if vyber_textu.isdigit():
        vyber_textu = int(vyber_textu)
        if vyber_textu in slovnik_textu.keys():
         
# počítám slova ve vybraném textu
            vybrany_text = TEXTS[int(vyber_textu)-1]  # nejdřív si vytáhnu string vybraného textu z listu
            slova = vybrany_text.split()              # poté si rozdělím text na slova do nového listu
            pocet_slov = len(slova)                   # na závěr spočítám počet prvků v listu

# počítám slova s počátečním velkým písmenem
            seznam_slov_title = []            
            for slovo in slova:
                if slovo.istitle():
                    seznam_slov_title.append(slovo)
            pocet_slov_title = len(seznam_slov_title)

# počítám slova se všemi velkými písmeny
            seznam_slov_upper = []
            for slovo in slova:
                if slovo.isupper():
                    seznam_slov_upper.append(slovo)
            pocet_slov_upper = len(seznam_slov_upper)

# počítám slova se všemi malými písmeny
            seznam_slov_lower = []
            for slovo in slova:
                if slovo.islower():
                    seznam_slov_lower.append(slovo)
            pocet_slov_lower = len(seznam_slov_lower)

# počítám všechna čísla v textu
            seznam_cisla = []
            for slovo in slova:
                if slovo.isnumeric():
                    seznam_cisla.append(slovo)
            pocet_cisel = len(seznam_cisla)

# suma všech čísel - bude potřeba převést všechny položky listu na integer a pak sečíst. Ale co čárky?
            seznam_cisla_int = [int(cislo) for cislo in seznam_cisla]
            soucet_cisel = sum(seznam_cisla_int)

            print(oddelovac,
                  f"There are {str(pocet_slov)} words in the selected text.",
                  f"There are {str(pocet_slov_title)} titlecase words.",
                  f"There are {str(pocet_slov_upper)} uppercase words.",
                  f"There are {str(pocet_slov_lower)} lowercase words.",
                  f"There are {str(pocet_cisel)} numeric strings.",
                  f"The sum of all the numbers {str(soucet_cisel)}", oddelovac, sep="\n")
        
# GRAF
            ocistena_slova = [slovo.strip(",.!?") for slovo in slova]
            delka_slova = []
            for slovo in ocistena_slova:
                delka_slova.append(len(slovo))

            data_graf = {}
        
            for delka in delka_slova:
                if delka in data_graf:
                    data_graf[delka] += 1
                else:
                    data_graf[delka] = 1

            razeni_klicu = sorted(data_graf.keys())
        
            print(f"{"LEN".rjust(3)}|{"OCCURENCIES".center(20)}|NR.", oddelovac, sep="\n")
            
            for delka in sorted(razeni_klicu):
                print(f"{str(delka).rjust(3)}|{("*" * data_graf[delka]).ljust(20)}|{data_graf[delka]}")

        else:
            print(f"invalid number, terminating the program..\n")
    else:
        print(f"invalid characters, terminating the program..\n")

# patří k podmínce ověření registrace a správného hesla uživatele
else:
    print(f"unregistered user, terminating the program..\n")