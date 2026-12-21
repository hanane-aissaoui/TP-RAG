
import os
from dotenv import load_dotenv
from google import genai

# Charger les variables du fichier .env
load_dotenv()

# Récupérer la clé API
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("La clé GEMINI_API_KEY est introuvable dans le fichier .env")

# Initialiser le client Gemini
client = genai.Client(api_key=API_KEY)


def generate_answer(question, context):
    prompt = f"""
    Tu es un assistant pédagogique spécialisé dans les cours informatiques.

    Réponds à la question uniquement à partir du contexte fourni.
    Si la réponse ne figure pas dans le contexte, indique clairement :
    "Je ne trouve pas cette information dans les documents fournis."

    Contexte :
    {context}

    Question :
    {question}

    Réponse :
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
