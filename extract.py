import fitz  # PyMuPDF
import json
import os

def extraire_texte(pdf_path):
    doc = fitz.open(pdf_path)
    texte = ""
    for page in doc:
        texte += page.get_text()
    return texte

def decouper_texte(text, max_length=300):
    phrases = text.split('.')
    chunks = []
    bloc = ""
    for phrase in phrases:
        if len(bloc) + len(phrase) < max_length:
            bloc += phrase + "."
        else:
            chunks.append(bloc.strip())
            bloc = phrase + "."
    if bloc:
        chunks.append(bloc.strip())
    return chunks

pdf_files = ["PME-RAPPORT.pdf", "PME2.pdf", "Rapport-annuel.pdf"] 

all_blocs = []

for pdf_file in pdf_files:
    if not os.path.exists(pdf_file):
        print(f"⚠️ Le fichier {pdf_file} n'existe pas.")
        continue

    print(f"📘 Traitement de {pdf_file}")
    texte = extraire_texte(pdf_file)
    blocs = decouper_texte(texte)

    for bloc in blocs:
        all_blocs.append({
            "texte": bloc,
            "source": pdf_file
        })

with open("blocs.txt", "w", encoding="utf-8") as f:
    json.dump(all_blocs, f, ensure_ascii=False, indent=2)

print(f"\n✅ {len(all_blocs)} blocs enregistrés dans blocs.txt avec source.")
