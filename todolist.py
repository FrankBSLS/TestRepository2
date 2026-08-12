todos = []

while True:
    print("\n--- ToDo-Liste ---")
    print("1. Aufgabe hinzufügen")
    print("2. Aufgaben anzeigen")
    print("3. Aufgabe als erledigt markieren")
    print("4. Beenden")

    auswahl = input("Auswahl: ")

    if auswahl == "1":
        aufgabe = input("Neue Aufgabe: ")
        todos.append([aufgabe, False])

    elif auswahl == "2":
        print("\nAufgaben:")

        nummer = 1

        for todo in todos:

            if todo[1] == True:
                status = "X"
            else:
                status = " "

            print(str(nummer) + ". [" + status + "] " + todo[0])

            nummer = nummer + 1

    elif auswahl == "3":
        print("\nAufgaben:")

        nummer = 1

        for todo in todos:
            print(str(nummer) + ". " + todo[0])
            nummer = nummer + 1

        nummer = int(input("Welche Aufgabe wurde erledigt? "))

        if nummer >= 1 and nummer <= len(todos):
            todos[nummer - 1][1] = True
            print("Aufgabe wurde als erledigt markiert.")
        else:
            print("Ungültige Nummer.")

    elif auswahl == "4":
        print("Programm beendet.")
        break

    else:
        print("Ungültige Eingabe.")