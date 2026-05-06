import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot conectado")

@bot.event
async def on_message(message):

    if message.author == bot.user:
        return

    if message.content.lower() == "hola":
        await message.channel.send("Hola")

    await bot.process_commands(message)

bot.run(os.getenv("TOKEN"))
