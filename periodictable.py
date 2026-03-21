"""
Układ okresowy pierwiastków, autor: Al Sweigart.
Wyświetla informacje o wszystkich pierwiastkach.
"""

import csv, sys, re

with open('periodictable.csv', encoding='utf-8') as elementsFile:   # zmień na utf-8 !!!
    elementsCsvReader = csv.reader(elementsFile, delimiter=',', quotechar='"')
    next(elementsCsvReader, None)   # ← to pomija pierwszy wiersz (nagłówek)
    elements = list(elementsCsvReader)

# Lista kolumn
ALL_COLUMNS = ['Liczba atomowa', 'Symbol', 'Pierwiastek', 'Etymologia nazwy',
               'Grupa', 'Okres', 'Masa atomowa', 'Gęstość', 
               'Temperatura topnienia', 'Temperatura wrzenia', 
               'Pojemność cieplna', 'Elektroujemność', 
               'Występowanie na Ziemi']

# Znajdź najdłuższy nagłówek dla wyrównania
LONGEST_COLUMN = max(len(key) for key in ALL_COLUMNS)

# Umieść dane pierwiastków w słowniku
ELEMENTS = {}

for line in elements:
    # Pomijaj niekompletne wiersze
    if len(line) < 13:
        print("Pomijam uszkodzony wiersz:", line)
        continue

    element = {
        'Liczba atomowa': line[0],
        'Symbol': line[1],
        'Pierwiastek': line[2],
        'Etymologia nazwy': line[3],
        'Grupa': line[4],
        'Okres': line[5],
        'Masa atomowa': line[6] + ' u', # jednostka masy atomowej
        'Gęstość': line[7] + ' g/cm^3',
        'Temperatura topnienia': line[8] + ' K',
        'Temperatura wrzenia': line[9] + ' K',
        'Pojemność cieplna': line[10] + ' J/(g*K)',
        'Elektroujemność': line[11],
        'Występowanie na Ziemi': line[12] + ' mg/kg'
    }

    # Usuń tekst w nawiasach kwadratowych np. [III][IV]
    for key, value in element.items():
        element[key] = re.sub(r'\[[IVX]+\]', '', value)

    # Dodaj element pod kluczami: liczba atomowa i symbol
    ELEMENTS[line[0]] = element
    ELEMENTS[line[1]] = element

# Informacje wstępne
print('Układ okresowy pierwiastków')
print('Autor: Al Sweigart')
print()


print("Wczytano wierszy po pominięciu uszkodzonych:", len(ELEMENTS))
if '1' in ELEMENTS:
    print("Znaleziono wodór:", ELEMENTS['1']['Pierwiastek'])
else:
    print("Wodór nie został wczytany – plik jest zły!")

# Główna pętla programu
while True:
    print('''               Układ okresowy pierwiastków
          1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18
       1  H                                                  He 
       2  Li Be                               B  C  N  O  F  Ne 
       3  Na Mg                               Al Si P  S  Cl Ar 
       4  K  Ca Sc Ti V  Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr 
       5  Rb Sr Y  Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I  Xe 
       6  Cs Ba La Hf Ta W  Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn 
       7  Fr Ra Ac Rf Db Sg Bh Hs Mt Ds Rg Cn Ng Fl Mc Lv Ts Og 

                Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Im Yb Lu 
                Th Pa U  Np Pu Am Cm Bk Cf Es Fm Md No Lr''')
    
    print('Podaj symbol pierwiastka lub liczbę atomową, by uzyskać więcej informacji '
          'na temat danego pierwiastka, albo KONIEC, by wyjść z programu.')
    
    response = input('> ').title()

    if response == 'Koniec':
        sys.exit()

    # Wyświetl dane wybranego pierwiastka
    if response in ELEMENTS:
        for key in ALL_COLUMNS:
            keyJustified = key.rjust(LONGEST_COLUMN)
            print(keyJustified + ': ' + ELEMENTS[response][key])
        input('Naciśnij Enter, aby kontynuować...')
    else:
        print('Nie znaleziono pierwiastka.')