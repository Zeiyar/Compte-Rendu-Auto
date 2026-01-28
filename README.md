# 🤖 Compte-Rendu-Auto

**Compte-Rendu-Auto** est un projet en cours visant à créer un **outil automatisé utilisant l’API OpenAI** pour générer des comptes rendus ou des textes structurés à partir d’entrées utilisateur.  
Ce projet expérimente l’intégration d’un petit **LLM (Large Language Model)** via l’API d’OpenAI pour automatiser la rédaction de contenu.

---

## 📌 Objectif du projet

Ce projet a pour objectifs :

- Expérimenter l’utilisation de l’**API OpenAI** pour générer du texte à partir d’une entrée simple. :contentReference[oaicite:0]{index=0}  
- Fournir une base de génération automatique de comptes rendus ou synthèses.  
- Créer une structure de code qui pourra évoluer vers un assistant IA plus complet.  
- Comprendre comment envoyer des requêtes à une API LLM et traiter les réponses.

---

## 🧠 Description du fonctionnement

Le projet contient plusieurs fichiers, par exemple :

📄 `api.py` – module Python qui gère les appels à l’API OpenAI  
📄 `generator.py` – script qui génère du texte à l’aide d’un prompt  
📄 `app.ts` – une éventuelle interface frontend en TypeScript  
📄 fichiers de test ou exemples (`test_word.docx`)  
📄 documents de conception (`compte_rendu_structure.docx`, `.pptx`)  
📄 `index.html` – interface utilisateur simple

👉 L’objectif est de permettre à un utilisateur d’entrer du texte ou des paramètres, puis d’appeler une requête à l’API OpenAI, et d’afficher ou stocker le résultat généré.

---

## 🛠️ Technologies utilisées

| Technologie | Rôle |
|-------------|------|
| **Python** | Scripts backend / logique IA |
| **OpenAI API** | Génération de texte (via LLM) :contentReference[oaicite:1]{index=1} |
| **TypeScript / HTML** | Interface utilisateur frontend (brouillon) |
| **JavaScript / DOM** | Interaction frontend |
| **Documents de conception** | Structure des idées et cahier des charges |

---

## 📦 Installation

1. **Cloner le dépôt**
```bash
git clone https://github.com/Zeiyar/Compte-Rendu-Auto.git
cd Compte-Rendu-Auto
Installer les dépendances Python

bash
Copier le code
pip install -r requirements.txt
Configurer l’API OpenAI

Crée un fichier .env à la racine

Ajoute ta clé API OpenAI :

bash
Copier le code
OPENAI_API_KEY=ta_cle_api_ici
👉 Assure-toi d’avoir une clé OpenAI valide avant de tester l’application 
OpenAI
.

🧪 Comment tester
Exécute le script Python :

bash
Copier le code
python api.py
Saisis une phrase ou un texte que tu veux transformer.

Le script envoie une requête à l’API OpenAI et affiche la réponse générée.

(Si tu as un frontend, ouvre index.html dans ton navigateur et teste l’interface)

📡 Exemple d’usage
Par exemple, si tu veux générer un résumé d’un texte long, tu peux appeler le script avec une entrée et l’API renverra un texte synthétique généré automatiquement.
(Ajoute ici un exemple de prompt + sortie si possible)

🔄 Améliorations prévues
✔️ Ajouter une interface utilisateur complète (web app)
✔️ Ajouter des paramètres de génération (length, style…)
✔️ Support de plusieurs modèles (GPT-4, GPT-5…)
✔️ Intégration de normes métier précises
✔️ Documentation d’API détaillée
✔️ Déploiement (backend + frontend)

📍 Ce que ce projet montre
Ce projet met en avant :

✔️ Expérimentation avec l’API OpenAI 
OpenAI

✔️ Intégration de génération de texte automatique
✔️ Structure de projet backend + frontend
✔️ Début de création d’une application IA interactive

📎 Notes
Ce projet est en développement. Certains fichiers (.py, .ts, .html) sont des points de départ et peuvent nécessiter une mise au propre ou une réécriture pour une version finale.

🔗 Liens utiles
📄 Documentation OpenAI API (quickstart) 
