import os
import platform

# Funktion zum Löschen des Bildschirms je nach Plattform
def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

# ... (Alle anderen Funktionen bleiben unverändert)

# Funktion zum Konvertieren von Einheiten
def convert_units():
    try:
        print("Einheitenkonverter")
        print("Verfügbare Einheiten:")
        print("1. Meter zu Fuß")
        print("2. Kilogramm zu Pfund")
        choice = input("Bitte wählen Sie eine Einheit zum Konvertieren: ")

        if choice == "1":
            meters = float(input("Geben Sie die Anzahl der Meter ein: "))
            feet = meters * 3.28084
            print(f"{meters} Meter entsprechen {feet} Fuß.")
        elif choice == "2":
            kilograms = float(input("Geben Sie die Anzahl der Kilogramm ein: "))
            pounds = kilograms * 2.20462
            print(f"{kilograms} Kilogramm entsprechen {pounds} Pfund.")
        else:
            print("Ungültige Auswahl.")

    except Exception as e:
        print(f"Fehler beim Konvertieren von Einheiten: {str(e)}")

# Hauptmenü der Anwendung
def main_menu():
    while True:
        clear_screen()
        print("Willkommen im erweiterten PC-Toolbox-Programm!")
        print("19. Einheiten konvertieren")
        print("20. Beenden")

        choice = input("Bitte wählen Sie eine Option: ")

        if choice == "19":
            convert_units()
            input("Drücken Sie Enter, um fortzufahren...")
        elif choice == "20":
            break
        else:
            input("Diese Option ist nicht verfügbar. Drücken Sie Enter, um fortzufahren.")

if __name__ == "__main__":
    main_menu()
