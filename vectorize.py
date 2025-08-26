from sentence_transformers import SentenceTransformer
import pickle
import json

# Charger les blocs
with open("blocs.txt", "r", encoding="utf-8") as f:
    blocs = json.load(f)

print(f"📄 {len(blocs)} blocs chargés.")

# Charger le modèle
model = SentenceTransformer("all-MiniLM-L6-v2")

# Générer les vecteurs
print("🧠 Génération des embeddings en cours...")
embeddings = model.encode(blocs)

# Vérifie la forme
print(f"✅ Embeddings générés : {len(embeddings)} vecteurs de dimension {len(embeddings[0])}")

# Sauvegarde dans un fichier
with open("vectors.pkl", "wb") as f:
    pickle.dump(embeddings, f)

print("💾 Vecteurs enregistrés dans vectors.pkl")
