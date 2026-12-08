import sqlite3

def connecter():
    connexion = sqlite3.connect("budget.db")
    connexion.execute("""
        CREATE TABLE IF NOT EXISTS operations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            categorie TEXT NOT NULL,
            montant REAL NOT NULL,
            type TEXT NOT NULL
        )
    """)
    return connexion

def ajouter_operation(date, categorie, montant, type_op):
    connexion = connecter()
    connexion.execute(
        "INSERT INTO operations (date, categorie, montant, type) VALUES (?, ?, ?, ?)",
        (date, categorie, montant, type_op),
    )
    connexion.commit()
    connexion.close()
    print("Opération ajoutée.")

def afficher_operations():
    connexion = connecter()
    curseur = connexion.execute(
        "SELECT id, date, categorie, montant, type FROM operations"
    )
    lignes = curseur.fetchall()
    connexion.close()

    if len(lignes) == 0:
        print("Aucune opération.")
    else:
        for ligne in lignes:
            print(ligne[0], "|", ligne[1], "|", ligne[2], "|", ligne[3], "|", ligne[4])

while True:
    print()
    print("1 - Ajouter une opération")
    print("2 - Afficher les opérations")
    print("3 - Quitter")
    choix = input("Ton choix : ").strip()

    if choix == "1":
        date = input("Date (AAAA-MM-JJ) : ").strip()
        categorie = input("Catégorie : ").strip()
        montant = float(input("Montant : "))
        type_op = input("Type (depense ou revenu) : ").strip().lower()
        ajouter_operation(date, categorie, montant, type_op)
    elif choix == "2":
        afficher_operations()
    elif choix == "3":
        print("À bientôt !")
        break
    else:
        print("Choix invalide.")            



