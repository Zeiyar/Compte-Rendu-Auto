from docx import Document
from docx.shared import Cm
from pptx import Presentation
from pptx.util import Cm as PptxCm
import os
from openai import OpenAI
from dotenv import load_dotenv
import requests
from pptx.util import Pt
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("Clé API chargée :", os.getenv("OPENAI_API_KEY") is not None)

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
STYLE_CHOISI = "but"  # bts / but / formel
if STYLE_CHOISI == "bts":
    intro_style = "Style très simple, phrases courtes, vocabulaire basique. Niveau étudiant BTS. sera rendu pour un professeur."
elif STYLE_CHOISI == "but":
    intro_style = "Style clair mais légèrement technique. Vocabulaire informatique simple. Niveau BUT. sera rendu pour un professeur."
else:
    intro_style = "Style formel, neutre, structuré. Convient à un rapport professionnel. Sera rendu pour un supérieur hiérarchique."
doc = "pptx" # word / pptx
if doc == "word":
    structure = """- Définition de chaque étape en fonction du contexte"""
else:
    structure = """- Titre de la diapositive
- phrase d'accroche
- Points clés à aborder"""

### Données du tp ###
texte_utilisateur = """
Sujet : Détection automatique d’objets dans une image via une application web

Étape : Interface utilisateur (Entrée)
Étape : Détection automatique des objets (Traitement)
Étape : Affichage des résultats (Sortie)(affichage de la photo avec un carré autour(bouding box) de l objet repéré (classe) et un pourcentage de confidence(%))
"""
### fonction pour generer du texte IA ###
def generer_texte_ia(action):
    style = STYLES[STYLE_CHOISI]["description"]
    
    prompt = f"""
    
    Consigne de style : {intro_style}.

INFOS :
- Etape : {action}

Structure du texte à générer sans réutiliser les titres :
{structure}

Contraintes :
- Si qu'une étape, faire un texte complet sinon court et concis 
- Chaque partie doivent être des résumés clairs et dynamique
- Compte rendu professionnel court 
- expliquer chaque étape
- Pas de liste numérotée
- Pas d'humour
- Pas de questions
- Pas de répétitions de phrases
- pas de redondance
- Pas de texte trop formel
- Pas de phrases trop longues
- Pas de jargon technique inutile
- Pas de langage soutenu
- Texte original
- En fonction du Sujet donné et du modèle fourni
"""
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
    texte = response.output_text

    
    print("=== TEXTE IA ===")
    print(texte)
    print("================")
    
    return texte

### Fonction pour telecharger une image unsplach ###

def telecharger_image_unsplash(query, images):
    access_key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not access_key:
        print("Clé Unsplash non trouvée dans les variables d'environnement.")
        return None
    
    url = "https://api.unsplash.com/search/photos"
    
    ##paramètres de recherche ##
    params = {
        "query": query,
        "per_page": 1
    }
    ## authorisation ##
    headers = {
        "Authorization": f"Client-ID {access_key}"
    }
    ## appel API ##
    response = requests.get(url, params=params, headers=headers)
    if response.status_code != 200:
        print("Erreur lors de la requête Unsplash :", response.status_code)
        return None
    
    ## résultat ##
    data = response.json()
    if not data["results"]:
        print("Aucune image trouvée pour la requête :", query)
        return None
    
    ## récupérer l'URL de l'image ##
    image_url = data["results"][0]["urls"]["regular"]
    ## télécharger l'image réél ##
    image_data = requests.get(image_url).content
    ## sauvegarder l'image ##
    with open(images, "wb") as fichier:
        fichier.write(image_data)
    print("Image téléchargée :", images)
    return images

def parser_input(texte):
    sujet = None
    etapes = []
    lignes = texte.strip().split("\n")
    for ligne in lignes:
        if not ligne:
            continue
        if ligne.startswith("Sujet :"):
            sujet = ligne.replace("Sujet :", "").strip()
        elif ligne.startswith("Étape :"):
            titre = ligne.replace("Étape :", "").strip()
            etapes.append({"titre": titre})
    return sujet, etapes


# extraire le sujet et les étapes
sujet,etapes = parser_input(texte_utilisateur)
print("SUJET :", sujet)
print("ETAPES :", etapes)

### Génération du document Word ou PowerPoint ###

if doc == "word":
    #1 Créer un document Word
    document = Document()

    #2 Ajouter un titre
    document.add_heading("Compte rendu - Test génération Word",
                     level=0
                     )
    #3 ajouter une intro + action + objectif + resultat + conclusion
    document.add_heading("1. Introduction", level=1)
    document.add_paragraph(generer_texte_ia(
        action="Introduction au compte rendu sur "+ sujet
        ))
    nom_image = f"images/etape_0.jpg"

    chemin_image = telecharger_image_unsplash(
        query=sujet,
        images=nom_image
        )
    if chemin_image and os.path.exists(chemin_image):
        document.add_picture(chemin_image, width=Cm(12))
        os.remove(chemin_image)

    numero = 2
    for etape in etapes :
        document.add_heading(f"{numero}. Étape : {etape['titre']}", level=1)
        
        try:
            print("➡️ Appel IA en cours...")
            texte = generer_texte_ia(
                action=etape["titre"]
                )
            print("✅ Texte IA généré")
        except Exception as e:
            print("❌ Erreur IA", e)
        
        document.add_paragraph(texte)
        #image
        nom_image = f"images/etape_{numero}.jpg"

        chemin_image = telecharger_image_unsplash(
            query=etape["titre"],
            images=nom_image
        )
        if chemin_image and os.path.exists(chemin_image):
            document.add_picture(chemin_image, width=Cm(12))
            os.remove(chemin_image)
        numero +=1
    # Conclusion
    document.add_heading(f"{numero}. Conclusion", level=1)
    document.add_paragraph(generer_texte_ia(
        action="Conclusion :"+ sujet
        ))
    nom_image = f"images/etape_{numero}.jpg"

    chemin_image = telecharger_image_unsplash(
        query=sujet + "end",
        images=nom_image
        )
    if chemin_image and os.path.exists(chemin_image):
        document.add_picture(chemin_image, width=Cm(12))
        os.remove(chemin_image)

    # Sauvegarder
    document.save("compte_rendu_structure.docx")
    print("✅ Document Word généré : compte_rendu_structure.docx")

else:  # doc == "pptx"
    # Créer une présentation PowerPoint
    presentation = Presentation()
    
    # Diapositive titre
    slide_titre = presentation.slides.add_slide(presentation.slide_layouts[6])  # Blanc
    title_box = slide_titre.shapes.add_textbox(PptxCm(1), PptxCm(2), PptxCm(23), PptxCm(3))
    title_frame = title_box.text_frame
    title_frame.text = f"Compte rendu - {sujet}"
    title_frame.paragraphs[0].font.size = Pt(54)
    title_frame.paragraphs[0].font.bold = True
    
    # Diapositive introduction
    slide_intro = presentation.slides.add_slide(presentation.slide_layouts[6])
    
    # Titre de la diapositive
    title_box = slide_intro.shapes.add_textbox(PptxCm(0.5), PptxCm(0.5), PptxCm(24), PptxCm(1))
    title_frame = title_box.text_frame
    title_frame.text = "1. Introduction"
    title_frame.paragraphs[0].font.size = Pt(44)
    title_frame.paragraphs[0].font.bold = True
    
    # Contenu introduction
    intro_text = generer_texte_ia(action="Introduction au compte rendu sur "+ sujet)
    content_box = slide_intro.shapes.add_textbox(PptxCm(0.5), PptxCm(1.8), PptxCm(23), PptxCm(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    content_frame.text = intro_text
    content_frame.paragraphs[0].font.size = Pt(18)
    
    # Image introduction
    nom_image = f"images/etape_0.jpg"
    chemin_image = telecharger_image_unsplash(query=sujet, images=nom_image)
    if chemin_image and os.path.exists(chemin_image):
        slide_intro.shapes.add_picture(chemin_image, PptxCm(14), PptxCm(1.8), height=PptxCm(5))
        os.remove(chemin_image)
    
    # Diapositives pour chaque étape
    numero = 2
    for etape in etapes:
        slide = presentation.slides.add_slide(presentation.slide_layouts[6])
        
        # Titre
        title_box = slide.shapes.add_textbox(PptxCm(0.5), PptxCm(0.5), PptxCm(24), PptxCm(1))
        title_frame = title_box.text_frame
        title_frame.text = f"{numero}. {etape['titre']}"
        title_frame.paragraphs[0].font.size = Pt(44)
        title_frame.paragraphs[0].font.bold = True
        
        # Contenu
        try:
            print("➡️ Appel IA en cours...")
            texte = generer_texte_ia(action=etape["titre"])
            print("✅ Texte IA généré")
        except Exception as e:
            print("❌ Erreur IA", e)
            texte = ""
        
        content_box = slide.shapes.add_textbox(PptxCm(0.5), PptxCm(1.8), PptxCm(23), PptxCm(5))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        content_frame.text = texte
        content_frame.paragraphs[0].font.size = Pt(18)
        
        # Image
        nom_image = f"images/etape_{numero}.jpg"
        chemin_image = telecharger_image_unsplash(query=etape["titre"], images=nom_image)
        if chemin_image and os.path.exists(chemin_image):
            slide.shapes.add_picture(chemin_image, PptxCm(14), PptxCm(1.8), height=PptxCm(5))
            os.remove(chemin_image)
        
        numero += 1
    
    # Diapositive conclusion
    slide_conclusion = presentation.slides.add_slide(presentation.slide_layouts[6])
    
    # Titre
    title_box = slide_conclusion.shapes.add_textbox(PptxCm(0.5), PptxCm(0.5), PptxCm(24), PptxCm(1))
    title_frame = title_box.text_frame
    title_frame.text = f"{numero}. Conclusion"
    title_frame.paragraphs[0].font.size = Pt(44)
    title_frame.paragraphs[0].font.bold = True
    
    # Contenu conclusion
    conclusion_text = generer_texte_ia(action="Conclusion : " + sujet)
    content_box = slide_conclusion.shapes.add_textbox(PptxCm(0.5), PptxCm(1.8), PptxCm(23), PptxCm(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    content_frame.text = conclusion_text
    content_frame.paragraphs[0].font.size = Pt(18)
    
    # Image conclusion
    nom_image = f"images/etape_{numero}.jpg"
    chemin_image = telecharger_image_unsplash(query=sujet + " end", images=nom_image)
    if chemin_image and os.path.exists(chemin_image):
        slide_conclusion.shapes.add_picture(chemin_image, PptxCm(14), PptxCm(1.8), height=PptxCm(5))
        os.remove(chemin_image)
    
    # Sauvegarder la présentation
    presentation.save("compte_rendu_structure.pptx")
    print("✅ Présentation PowerPoint générée : compte_rendu_structure.pptx")
