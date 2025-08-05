import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Connecté comme {bot.user} ! Le bot est prêt.")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# Utilise le token stocké dans les variables d’environnement
TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
