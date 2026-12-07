import sqlite3

connexion = sqlite3.connect("budget.db")
curseur = connexion.cursor()

curseur.execute("""
    CREATE TABLE IF NOT EXISTS operations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        categorie TEXT NOT NULL,
        montant REAL NOT NULL,
        type TEXT NOT NULL
    )
""") 

connexion.commit()
connexion.close()

print("Base de données prete.")