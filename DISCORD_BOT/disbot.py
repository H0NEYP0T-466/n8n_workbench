import discord
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────
#  CONFIG — fill these in
# ─────────────────────────────────────────
DISCORD_TOKEN   = os.getenv("DISCORD_TOKEN",)
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "http://localhost:5678/webhook/discord-bot")
BOT_PREFIX      = ""          # optional: only respond to messages starting with this (set to "" for all)
IGNORE_BOTS     = True         # ignore messages from other bots
# ─────────────────────────────────────────
print("DISCORD_TOKEN:", DISCORD_TOKEN)
intents = discord.Intents.default()
intents.message_content = True   # ← must be enabled in Discord Dev Portal too!

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"✅ Isabella is online as {client.user}")
    print(f"📡 Forwarding messages to: {N8N_WEBHOOK_URL}")


@client.event
async def on_message(message: discord.Message):
    # Ignore own messages
    if message.author == client.user:
        return

    # Ignore other bots if configured
    if IGNORE_BOTS and message.author.bot:
        return

    # Optional prefix filter (leave BOT_PREFIX = "" to respond to everything)
    content = message.content.strip()
    if BOT_PREFIX and not content.startswith(BOT_PREFIX):
        return
    if BOT_PREFIX:
        content = content[len(BOT_PREFIX):].strip()

    if not content:
        return

    # Show typing indicator while processing
    async with message.channel.typing():
        try:
            response = requests.post(
                N8N_WEBHOOK_URL,
                json={
                    "message":    content,
                    "author":     str(message.author),
                    "author_id":  str(message.author.id),
                    "channel_id": str(message.channel.id),
                },
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            ai_reply = data.get("output", "Sorry, I couldn't process that! 😅")

        except requests.exceptions.Timeout:
            ai_reply = "⏳ The AI took too long to respond. Try again!"
        except requests.exceptions.ConnectionError:
            ai_reply = "❌ Couldn't reach the AI backend. Is n8n running?"
        except Exception as e:
            ai_reply = f"⚠️ Something went wrong: {str(e)}"

    # Send reply back to same channel
    # Split long messages (Discord limit = 2000 chars)
    if len(ai_reply) <= 2000:
        await message.channel.send(ai_reply)
    else:
        # Split into chunks
        chunks = [ai_reply[i:i+1990] for i in range(0, len(ai_reply), 1990)]
        for chunk in chunks:
            await message.channel.send(chunk)


client.run(DISCORD_TOKEN)