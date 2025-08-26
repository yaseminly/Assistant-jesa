import json
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Charger les blocs avec sources
with open("blocs.txt", "r", encoding="utf-8") as f:
    blocs = json.load(f)

# Charger les vecteurs
with open("vectors.pkl", "rb") as f:
    embeddings = pickle.load(f)

# Tri des documents de manière stable
sources = sorted(list({bloc["source"] for bloc in blocs}))

# Choisir un PDF spécifique ou tous
print("📂 Documents disponibles :")
for i, s in enumerate(sources, 1):
    print(f"{i}. {s}")
print("0. Tous les documents")

# Demander choix utilisateur
choix = input("Sélectionne un PDF (par numéro) : ")

try:
    choix = int(choix)
    if choix < 0 or choix > len(sources):
        raise ValueError("Numéro hors limite")

    if choix == 0:
        filtres_blocs = blocs
        filtres_embeddings = embeddings
        selected_source = "Tous les documents"
    else:
        selected_source = sources[choix - 1]
        groupes = [(b, e) for b, e in zip(blocs, embeddings) if b["source"] == selected_source]

        if not groupes:
            print("❌ Aucun bloc trouvé pour ce document.")
            exit()

        filtres_blocs, filtres_embeddings = zip(*groupes)
        filtres_blocs = list(filtres_blocs)
        filtres_embeddings = np.array(filtres_embeddings)

except Exception as e:
    print(f"❌ Choix invalide ({e}). Fin du programme.")
    exit()

# Encoder la question
question = input("\n🧠 Pose ta question : ")
model = SentenceTransformer("all-MiniLM-L6-v2")
vecteur_question = model.encode([question])

# Calcul de similarité
similarites = cosine_similarity(vecteur_question, filtres_embeddings)[0]
top_indices = np.argsort(similarites)[-3:][::-1]

# Affichage
print(f"\n📄 Recherche dans : {selected_source}")
print("\n🔍 Résultats les plus pertinents :")
for idx in top_indices:
    bloc = filtres_blocs[idx]
    print(f"\n--- Score : {similarites[idx]:.2f} | Source : {bloc['source']} ---")
    print(bloc["texte"])
