# 💊 Med-Info

Application web permettant de rechercher des informations complètes 
sur les médicaments, traduites automatiquement en français.
Conçue pour le grand public en Afrique francophone.

---

## 🌍 Pourquoi ce projet ?

Les informations médicales disponibles en ligne sont majoritairement
en anglais. Med-Info interroge les bases de données américaines (FDA)
et traduit automatiquement les résultats en français, rendant ces
informations accessibles à tous.

---

## ✨ Fonctionnalités

- 🔍 Recherche de médicament par nom (générique ou commercial)
- 🌐 Traduction automatique EN → FR
- 💾 Cache SQLite (résultats instantanés après la première recherche)
- 🕐 Historique des recherches consultable
- 💊 20 médicaments fréquents en Afrique francophone (accès direct)
- 📱 Design responsive (mobile first)
- 📋 Logging complet (fichier + terminal)

---

## 🛠️ Stack technique

| Élément | Technologie |
|---|---|
| Langage | Python 3 |
| Framework web | Flask |
| APIs externes | FDA Drug Label API + RxNorm API |
| Traduction | deep-translator (Google Translate) |
| Base de données | SQLite |
| Frontend | HTML + CSS + Jinja2 |

---

## 📁 Architecture du projet
Med-Info/
│
├── api/
│   ├── fda_client.py        → Appels API FDA
│   ├── rxnorm_client.py     → Normalisation des noms
│   └── translator.py        → Traduction EN → FR
│
├── models/
│   └── medicament.py        → Classe Medicament
│
├── services/
│   └── recherche.py         → Logique métier + cache DB
│
├── database/
│   └── db.py                → Fonctions SQLite (CRUD)
│
├── templates/               → Pages HTML (Jinja2)
├── static/css/              → Styles (palette Figma)
├── app.py                   → Point d'entrée Flask
└── main.py                  → Version console

---

## 🚀 Installation et lancement

### 1. Cloner le projet
\```bash
git clone https://github.com/TON-USERNAME/Med-Info.git
cd Med-Info
\```

### 2. Créer l'environnement virtuel
\```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
\```

### 3. Installer les dépendances
\```bash
pip install flask requests deep-translator
\```

### 4. Lancer l'application
\```bash
python app.py
\```

### 5. Ouvrir dans le navigateur
http://127.0.0.1:5000

---

## 📱 Pages disponibles

| URL | Description |
|---|---|
| `/` | Accueil — recherche + 20 médicaments fréquents |
| `/resultat` | Résultat de la recherche |
| `/recherche/<nom>` | Recherche directe (cartes cliquables) |
| `/historique` | Historique des recherches |
| `/a-propos` | À propos du projet |

---

## 🎨 Design

- Mobile First (390 × 844px — iPhone 13 & 14)
- Palette médicale personnalisée (Figma)
- Responsive (mobile + tablette + desktop)
- CSS Grid 2 colonnes pour les cartes médicaments

---

## 👨‍💻 Auteur

Projet réalisé dans le cadre de la formation **IRT1 — Développement d'applications**
Objectif : progression de débutant à niveau senior en Python d'ici fin 2026.

---

## 📄 Licence

MIT License
