import os
import chainlit as cl
import json
from fuzzywuzzy import fuzz
from langchain.chat_models import ChatGooglePalm
from langchain.schema import HumanMessage, SystemMessage

# 🔐 Authentification via users.json
class AuthManager:
    def __init__(self, users_file):
        self.users = self.load_users(users_file)

    def load_users(self, path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Erreur chargement users.json: {e}")
            return []

    def authenticate_user(self, username, password):
        for user in self.users:
            if user["username"] == username and user["password"] == password:
                return True, {"username": username}
        return False, None

auth_manager = AuthManager("users.json")

@cl.password_auth_callback
def auth_callback(username: str, password: str):
    success, user_data = auth_manager.authenticate_user(username, password)
    if success:
        return cl.User(identifier=user_data["username"])
    return None

# 🔧 Configuration Gemini
os.environ["GOOGLE_API_KEY"] = "AIzaSyD7SuadY0dRGWbt_pLdzmFmqgn4V_NlI0w"
llm = ChatGooglePalm(model="chat-bison@001", temperature=0.7)

# 📁 Chargement des documents
with open("documents.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

SIMILARITY_THRESHOLD = 60  # seuil de similarité

# 🟢 Début du chat
@cl.on_chat_start
async def on_chat_start():
    user = cl.user_session.get("user")
    if user:
        await cl.Message(
            content=f"""
# 👋 Bonjour **{user.identifier}** !

Bienvenue dans l’assistant documentaire de JESA 📁.

Posez une question sur :
- *PME2*
- *PME-RAPPORT*
- *Rapport-annuel*
            
> _N’hésitez pas à poser votre question clairement pour obtenir la meilleure réponse._
"""
        ).send()
# 💬 Gestion des messages
@cl.on_message
async def on_message(message: cl.Message):
    user = cl.user_session.get("user")
    if not user:
        await cl.Message(content="🚫 Vous devez vous connecter.").send()
        return

    user_input = message.content.lower()
    matched_responses = []

    # Recherche documentaire floue
    for doc in documents:
        for keyword in doc["keywords"]:
            score = fuzz.partial_ratio(user_input, keyword.lower())
            if score >= SIMILARITY_THRESHOLD:
                matched_responses.append(doc["response"])
                break

    # Si un document correspond ➜ répondre avec info documentaire
    if matched_responses:
        for res in matched_responses:
            await cl.Message(content=res).send()
    else:
        # Sinon, générer une réponse avec Gemini
        try:
            messages = [
                SystemMessage(content="Tu es un assistant utile et professionnel de JESA. Réponds en français."),
                HumanMessage(content=message.content)
            ]
            response = llm.invoke(messages)
            await cl.Message(content=response.content).send()
        except Exception as e:
            await cl.Message(content=f"❌ Erreur Gemini : {e}").send()
