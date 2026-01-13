from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class InputData(BaseModel):
    sujet: str
    etapes: List[str] 
    
@app.post("/generer")
def generer(data: InputData):
    print("Sujet reçu:", data.sujet)
    print("Étapes reçues:", data.etapes)
    
    sujet = data.sujet
    etapes = data.etapes
    
    # Logique de génération de contenu basée sur le sujet et les étapes
    contenu = f"Contenu généré pour le sujet: {sujet}\n"
    for i, etape in enumerate(etapes, start=1):
        contenu += f"Étape {i}: {etape}\n"
    
    return {"contenu": contenu}