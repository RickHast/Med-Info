import logging
from flask import Flask, render_template, request
from services.recherche import search_medicament
from database.db import init_db, ajouter_historique, get_historique
import urllib.parse


# Configuration du logging
logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s %(levelname)-8s %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("med_info.log"), # Sauvegarde dans un fichier
        logging.StreamHandler() # Affiche aussi dans terminal
    ]
)


app = Flask(__name__)
init_db() # initialise la DB au démarrage


@app.route("/")
def index():
    return render_template("index.html")



@app.route("/resultat", methods=["POST"])
def resultat():
    med_name = request.form.get("medicament", "").strip()

    if not med_name:
        logging.warning("Recherche vide soumise")
        return render_template("index.html", erreur = "Veuillez entrer un nom de médicament.")
    
    logging.info(f"Recherche lancée : {med_name}")
    medicament = search_medicament(med_name)

    if medicament is None:
        logging.warning(f"Médicament non trouvé : {med_name}")
        return render_template("index.html", erreur = f"Médicament '{med_name}' non trouvé.")

    ajouter_historique(med_name) #sauvegarde dans historique
    logging.info(f"Médicament trouvé : {medicament.name}")
    return render_template("resultat.html", medicament = medicament)



@app.route("/recherche/<path:nom>")
def recherche_directe(nom):
    nom = urllib.parse.unquote(nom).strip()
    logging.info(f"Recherche directe : {nom}")
    medicament = search_medicament(nom)

    if medicament is None:
        logging.warning(f"Médicament non trouvé : {nom}")
        return render_template("index.html", erreur=f"Médicament '{nom}' non trouvé.")
    
    ajouter_historique(nom) # sauvegarder dans l'historique
    logging.info(f"Médicament trouvé : {medicament.name}")
    return render_template("resultat.html", medicament=medicament)


@app.route("/historique")
def historique():
    recherches = get_historique(limite=20)
    return render_template("historique.html", recherches=recherches)


@app.route("/a-propos")
def a_propos():
    return render_template("a_propos.html")


if __name__ == "__main__":
    app.run(debug=True)