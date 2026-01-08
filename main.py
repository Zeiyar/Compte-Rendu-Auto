from docx import Document
from docx.shared import Cm
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("Clé API chargée :", os.getenv("OPENAI_API_KEY") is not None)

### modèle ###
MODELE_INTRO = (
    "Ce Compte rendu présente les différentes étapes réalisée "
    "lors de {sujet}"
)
MODELE_ETAPE = (
    "Dans un premier temps, {action}.\n"
    "Cette étape permet de {objectif}.\n\n"
    "Résultat :\n{resultat}."
)

MODELE_CONCLUSION = (
    "L’ensemble des étapes a permis de mener à bien le travail demandé. "
    "L’environnement est désormais fonctionnel."
)
### Choisir le style de l ia BTS BUT FORMEL ###

STYLES = {
    "bts":{"description":(
        "Style très simple, phrases courtes, vocabulaire basique. "
        "Niveau étudiant BTS."
        )},
    "but":{"description":(
        "Style clair mais légèrement technique. "
        "Vocabulaire informatique simple. Niveau BUT."
        )},
    "formel":{"description":(
        "Style formel, neutre, structuré. "
        "Convient à un rapport professionnel."
        )}
}

### Choisir style => bouton plus tard ###
STYLE_CHOISI = "bts"  # bts / but / formel

### fonction pour generer du texte IA ###
def generer_texte_ia(action,objectif,resultat):
    style = STYLES[STYLE_CHOISI]["description"]
    
    prompt = f"""Tu es un développeur ia qui doit faire un compte rendu.
    
    Consigne de style : {style}.
    
STRUCTURE À RESPECTER (exemple) :
"Dans un premier temps, une action a été réalisée.
Cette étape permet d’atteindre un objectif.
Résultat :
Un résultat est obtenu."

INFOS :
- Action : {action}
- Objectif : {objectif}
- Résultat : {resultat}

Contraintes :
- Longueur modérée
- Pas de langage soutenu
- Texte original
"""
    response = client.responses.create(model="gpt-4.1-mini",input=prompt)
    texte = response.output[0].content[0].text
    
    print("=== TEXTE IA ===")
    print(texte)
    print("================")
    
    return texte

### Données du tp ###
sujet = "l’installation d’un environnement de développement"

etapes = [
    {
        "titre": "Installation de Visual Studio Code",
        "action": "Visual Studio Code a été téléchargé puis installé sur la machine",
        "objectif": "disposer d’un éditeur de code",
        "resultat": "le logiciel s’ouvre correctement",
        "image": "images/bonhommevalise.png"
    },
    {
        "titre": "Installation de Node.js",
        "action": "Node.js a été installé",
        "objectif": "exécuter des applications JavaScript",
        "resultat": "la commande node -v fonctionne",
        "image": "images/white-little-man-architect-isolated-background-48176970.png"
    }
]

#1 Créer un document Word
document = Document()

#2 Ajouter un titre
document.add_heading("Compte rendu - Test génération Word",
                     level=0
                     )
#3 ajouter une intro + action + objectif + resultat + conclusion
document.add_heading("1. Introduction", level=1)
document.add_paragraph(MODELE_INTRO.format(sujet=sujet))

numero = 2
for etape in etapes :
    document.add_heading(f"{numero}. Étape : {etape['titre']}", level=1)
    
    try:
        print("➡️ Appel IA en cours...")
        texte = generer_texte_ia(
            action=etape["action"],
            objectif=etape["objectif"],
            resultat=etape["resultat"]
        )
        print("✅ Texte IA généré")
    except Exception as e:
        print("❌ Erreur IA, fallback modèle :", e)
        texte = MODELE_ETAPE.format(
            action=etape["action"],
            objectif=etape["objectif"],
            resultat=etape["resultat"]
        )
    
    document.add_paragraph(texte)
    #image
    document.add_picture(etape["image"], width=Cm(10))
    
    numero +=1
document.add_heading(f"{numero}. Conclusion", level=1)
document.add_paragraph(MODELE_CONCLUSION)

# Sauvegarder
document.save("compte_rendu_structure.docx")