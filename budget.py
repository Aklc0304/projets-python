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

