import csv, sys, re

def load_elements():
    # Używamy utf-8, aby polskie znaki (Ż, ł) w końcu działały
    try:
        with open('periodictable.csv', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
        
        processed_data = []
        for line in lines:
            line = line.strip()
            if not line: continue
            
            # Jeśli cały wiersz jest w cudzysłowie "1,H,..." -> usuwamy go
            if line.startswith('"') and line.endswith('"'):
                line = line[1:-1]
            
            # Teraz parsujemy linię jako CSV (obsługując podwójne cudzysłowy w środku)
            reader = csv.reader([line], delimiter=',', quotechar='"')
            processed_data.append(next(reader))
            
        return processed_data
    except Exception as e:
        print(f"Błąd: {e}")
        return []

raw_data = load_elements()
ELEMENTS = {}

ALL_COLUMNS = ['Liczba atomowa', 'Symbol', 'Pierwiastek', 'Etymologia nazwy',
               'Grupa', 'Okres', 'Masa atomowa', 'Gęstość', 
               'Temperatura topnienia', 'Temperatura wrzenia', 
               'Pojemność cieplna', 'Elektroujemność', 
               'Występowanie na Ziemi']

for line in raw_data:
    if len(line) < 3: continue
    
    # Wyciągamy czystą liczbę (pozbywamy się ukrytych znaków)
    atomic_num = "".join(filter(str.isdigit, line[0]))
    if not atomic_num: continue
    
    symbol = line[1].strip()

    def clean(idx, unit=""):
        if idx < len(line):
            val = line[idx].strip()
            # Usuwamy przypisy typu [III]
            val = re.sub(r'\[[IVX]+\]', '', val)
            return f"{val} {unit}".strip() if val and val != "â€”" else "brak danych"
        return "brak danych"

    element = {
        'Liczba atomowa': atomic_num,
        'Symbol': symbol,
        'Pierwiastek': clean(2),
        'Etymologia nazwy': clean(3),
        'Grupa': clean(4),
        'Okres': clean(5),
        'Masa atomowa': clean(6, 'u'),
        'Gęstość': clean(7, 'g/cm^3'),
        'Temperatura topnienia': clean(8, 'K'),
        'Temperatura wrzenia': clean(9, 'K'),
        'Pojemność cieplna': clean(10, 'J/(g*K)'),
        'Elektroujemność': clean(11),
        'Występowanie na Ziemi': clean(12, 'mg/kg')
    }

    ELEMENTS[atomic_num] = element
    ELEMENTS[symbol.title()] = element

print(f"SUKCES! Wczytano {len(ELEMENTS)//2} pierwiastków.")

while True:
    choice = input("\nPodaj symbol/liczbę lub KONIEC: ").strip().title()
    if choice == "Koniec": break
    
    if choice in ELEMENTS:
        print("-" * 50)
        for col in ALL_COLUMNS:
            print(f"{col.rjust(22)}: {ELEMENTS[choice][col]}")
        print("-" * 50)
    else:
        print(f"Nie znaleziono: {choice}")