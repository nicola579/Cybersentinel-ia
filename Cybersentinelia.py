import psutil
import sqlite3

# Connexion à la base de données
db = sqlite3.connect("cybersentinel.db")
cursor = db.cursor()

# Création de la base de données
cursor.execute("""
CREATE TABLE IF NOT EXISTS processus (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pid INTEGER UNIQUE,
    nom TEXT,
    ram REAL
)
""")

print("=== CyberSentinel AI ===")

# Parcours de tous les processus
for p in psutil.process_iter(['pid', 'name', 'memory_percent']):
    try:
        info = p.info

        pid = info["pid"]
        nom = info["name"]
        ram = round(info["memory_percent"], 2)

        # Vérifier si ce processus est déjà dans la base
        cursor.execute("SELECT * FROM processus WHERE pid = ?", (pid,))
        resultat = cursor.fetchone()

        if resultat is None:
            cursor.execute(
                "INSERT INTO processus(pid, nom, ram) VALUES(?, ?, ?)",
                (pid, nom, ram)
            )

            print(f"Nouveau processus : {nom}")
            print(f"PID : {pid}")
            print(f"RAM : {ram}%")
            print("------------------------")
        else:
            print(f"{nom} est déjà enregistré.")

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

# Sauvegarder les modifications 
db.commit()

# Fermer  la base de données
db.close()

print("Analyse terminée.")