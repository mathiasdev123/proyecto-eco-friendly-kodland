import discord
import os
import random
from discord.ext import commands
import time

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def consejo(ctx):
    carpeta = "memes"
    archivos = os.listdir(carpeta)
    enviar = random.choice(archivos)
    ruta = os.path.join(carpeta, enviar)

    with open(ruta, "rb") as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
        
def relog_climatico():
    """Script para calcular el tiempo restante hasta una fecha específica."""
    while True:
        calculo = 1879243200 - int(time.time())
        return calculo
    
@bot.command()
async def mequeda(ctx):
    await ctx.send(relog_climatico())

bot.run("MTQ1Mjc5NjU0NDg0Njc5NDg2Ng.GFO5Ju.U0-gbUG4eL63bRf3nw_tnQuFw6W2nN1cWTvM7o")