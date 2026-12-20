import asyncio
import os
import threading
import discord
from flask import Flask

# Servidor web simple para mantener el servicio activo en Render
app = Flask("")


@app.route("/")
def home():
  return "¡Cúpula Bot está en línea y funcionando!"


def run_web():
  port = int(os.environ.get("PORT", 8080))
  app.run(host="0.0.0.0", port=port)


# Configuración del bot con intents habilitados (incluyendo reacciones y miembros)
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True
client = discord.Client(intents=intents)

# Diccionario que conecta cada emoji de bandera con el nombre del país
COUNTRY_ROLES = {
    "🇨🇴": "Colombia",
    "🇲🇽": "México",
    "🇪🇸": "España",
    "🇻🇪": "Venezuela",
    "🇵🇷": "Puerto Rico",
    "🇪🇨": "Ecuador",
    "🇦🇷": "Argentina",
    "🇨🇱": "Chile",
    "🇧🇴": "Bolivia",
    "🇬🇹": "Guatemala",
    "🇸🇻": "El Salvador",
    "🇭🇳": "Honduras",
    "🇳🇮": "Nicaragua",
    "🇨🇷": "Costa Rica",
    "🇵🇦": "Panamá",
    "🇨🇺": "Cuba",
    "🇩🇴": "República Dominicana",
    "🇵🇪": "Perú",
    "🇵🇾": "Paraguay",
    "🇺🇾": "Uruguay",
}

RULES_CHANNEL_ID = 1557187229133181060
AUTOROLE_CHANNEL_ID = 1557197785684508733


@client.event
async def on_ready():
  print(f"¡Cúpula Bot se ha conectado con éxito como {client.user}!")

  # 1. Canal de Reglas
  rules_channel = client.get_channel(RULES_CHANNEL_ID)
  if not rules_channel:
    try:
      rules_channel = await client.fetch_channel(RULES_CHANNEL_ID)
    except Exception as e:
      print(f"No se pudo obtener el canal de reglas: {e}")
      rules_channel = None

  if rules_channel:
    messages = [m async for m in rules_channel.history(limit=10)]
    already_sent = any(
        m.author == client.user
        and m.embeds
        and m.embeds[0].title == "REGLAS DE LA CÚPULA"
        for m in messages
    )

    if not already_sent:
      embed_rules = discord.Embed(
          title="REGLAS DE LA CÚPULA",
          description=(
              "🔹 - Información Básica\n"
              "> Es importante hacer énfasis que el servidor cuenta con un"
              " ambiente y humor bastante característico de nuestra comunidad"
              " en La Cúpula, por lo tanto el staff del servidor aplica"
              " sanciones de acuerdo a una evaluación y contexto de cualquier"
              " situación particular.\n\n"
              "🔹 - Respeto\n"
              "> ・El servidor cuenta con una forma de ser y humor que puede"
              " rozar la falta de respeto, sin embargo, una falta de respeto no"
              " consensuada, cualquier tipo de amenaza, acoso, toxicidad,"
              " difamación, discriminación de cualquier tipo entre otros hacia"
              " un usuario no está permitido y se sancionará de manera"
              " correspondiente.\n"
              "> ・No esta permitido acosar a nadie usando la foto de perfil o"
              " enviando fotos privadas de los usuarios, en caso de hacerlo se"
              " procederá con una sanción respectiva.\n\n"
              "🔹 - Spam/Flood/Scam\n"
              "> ・No se permite ningún tipo de Spam/Flood/Scam en el"
              " servidor.\n"
              "> ・Se considera Spam cualquier tipo de promoción ya sea de una"
              " red social o link para la promoción del mismo que no este"
              " relacionado con el servidor, también aplica si se le hace por"
              " MD a un usuario.\n"
              "> ・Se considera Flood la repetición de más de 5 veces un"
              " mensaje en el servidor, ya sea un emote o texto.\n"
              "> ・Se considera Scam cualquier tipo de estafa (Esta da una"
              " sanción permanente sin posibilidad de apelación)\n\n"
              "🔹 - Contenido NSFW +18\n"
              "> ・Esta totalmente prohibido enviar cualquier tipo de contenido"
              " multimedia de carácter NSFW +18, obsceno o gore, en caso de"
              " hacerlo será baneo permanente sin posibilidad de apelación."
              " También aplica ponerse de perfil fotos de este mismo"
              " carácter.\n\n"
              "🔹 - Staff\n"
              "> ・ Es importante respetar al staff del servidor, no solo porque
