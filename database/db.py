import sqlite3
import logging
from datetime import datetime

DB_PATH = "med_info.db" # nom du fichier de base de données


def get_connection():
    """
    Ouvre une connexion au fichier .db
    Si le fichier n'existe pas, SQLite le crée automatiquement
    """
    conn = sqlite3.connect(DB_PATH)

    # row_factory permet d'accéder aux colonnes par NOM
    conn.row_factory = sqlite3.Row

    return conn


def init_db():
    """
    Crée les tables au premier lancement
    CREATE TABLE IF NOT EXISTS = créer seulement si elle n'existe pas;
    pas d'erreur si on relance l'app
    """
    conn = get_connection()
    cursor = conn.cursor() # curseur = stylo qui écrit dans la DB

    # Création table historique
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS historique(
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        nom_recherche   TEXT NOT NULL,
        date_recherche  TEXT NOT NULL
        )
    """)
    # INTEGER PRIMARY KEY AUTOINCREMENT = id généré automatiquement (1,2,3,...)
    # TEXT NOT NULL = text obligatoire, pas vide

    # création table cache médicaments
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicaments_cache (
            id                  INTEGER PRIMARY KEY AUTOINCREMENT,
            nom_recherche       TEXT NOT NULL UNIQUE,
            nom                 TEXT,
            usage               TEXT,
            dosage              TEXT,
            adverse_reactions    TEXT,
            warnings            TEXT,
            date_ajout          TEXT NOT NULL
        )
    """)
    # UNIQUE = un seul enregistrement par médicament (pas de doublons)

    conn.commit()   # valide et sauvegarde les changements
    conn.close()    # ferme la connexion (bonne pratique !)
    logging.info("Base de données initialisée")


def ajouter_historique(nom_recherche: str):
    """Enregistre une recherche dans l'historique."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO historique (nom_recherche, date_recherche) VALUES (?, ?)",
        (nom_recherche, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    # Les "?" sont des placeholders sécurisés
    # protège contre les injections SQL

    conn.commit()
    conn.close()
    logging.info(f"Historique ajouté : {nom_recherche}")


def get_historique(limite: int = 10):
    """Retourne les dernières recherches."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """SELECT nom_recherche, date_recherche
            FROM historique
            ORDER BY id DESC
            LIMIT ?""",
          (limite,)
    )
    # ORDER BY id DESC = du plus récent au plus ancien
    # LIMIT ? = on prend seulement les x dernières

    resultats = cursor.fetchall() # récupère toutes les lignes
    conn.close()
    return resultats


def get_cache_medicament(nom_recherche: str):
    """Cherche un médicament dans le cache."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM medicaments_cache WHERE nom_recherche = ?",
        (nom_recherche,)
    )

    resultat = cursor.fetchone() # récupère UNE seule ligne
    conn.close()
    return resultat # None si pas trouvé


def sauvegarder_cache_medicament(nom_recherche: str, medicament):
    """Sauvegarde un médicament dans le cache."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO medicaments_cache
        (nom_recherche, nom, usage, dosage, adverse_reactions, warnings, date_ajout)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        nom_recherche,
        medicament.name,
        medicament.usage,
        medicament.dosage,
        medicament.adverse_reactions,
        medicament.warnings,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    # INSERT OR REPLACE = si le médicament existe déja, on le remplace
    # évite les doublons grâce au UNIQUE sur nom_recherche

    conn.commit()
    conn.close()
    logging.info(f"Cache DB sauvegardé : {nom_recherche}")

