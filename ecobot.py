import discord
import random
import unicodedata
from discord.ext import commands
# ---------- FUNCIONES ----------
def normalizar(texto: str) -> str:
    texto = texto.lower()
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
# ---------- INTENTS ----------
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
# ---------- EVENTOS ----------
@bot.event
async def on_ready():
    print(f'🌍 EcoBot conectado como {bot.user}')
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("⚠️ Te faltó escribir el objeto.\nEjemplo: `$reciclar botella`")
    else:
        raise error
# ---------- COMANDOS ----------
@bot.command()
async def tip(ctx):
    tips = [
        "Usa botellas reutilizables 💧",
        "Apaga las luces que no uses 💡",
        "Lleva bolsa de tela al mercado 🛍️",
        "Desconecta cargadores cuando no los uses 🔌",
        "Reutiliza frascos de vidrio 🫙"
    ]
    await ctx.send("🌱 Consejo ecológico: " + random.choice(tips))
@bot.command()
async def reciclar(ctx, objeto: str):
    objeto = normalizar(objeto)
    if objeto == "botella":
        await ctx.send("Las botellas plásticas van al contenedor de plástico ♻️")
    elif objeto == "papel":
        await ctx.send("El papel va al contenedor de papel 📄")
    elif objeto == "vidrio":
        await ctx.send("El vidrio va al contenedor de vidrio 🍾")
    elif objeto == "lata":
        await ctx.send("Las latas van al contenedor de metal 🥫")
    else:
        await ctx.send("No tengo información sobre ese objeto 🌍")
@bot.command()
async def dato(ctx):
    datos = [
        "Una botella de plástico tarda más de 400 años en degradarse 😱",
        "Reciclar una lata ahorra energía para 3 horas de TV 📺",
        "Los océanos producen más del 50% del oxígeno 🌊",
        "Cada minuto se compran un millón de botellas plásticas 🧴"
    ]
    await ctx.send("🌎 Dato ecológico: " + random.choice(datos))
@bot.command()
async def tiempo(ctx, objeto: str):
    objeto = normalizar(objeto)
    tiempos = {
        "plastico": "El plástico puede tardar más de 400 años en degradarse 🧴",
        "papel": "El papel tarda entre 2 y 6 semanas 📄",
        "vidrio": "El vidrio puede tardar miles de años 🍾",
        "lata": "Una lata tarda unos 200 años 🥫"
    }
    if objeto in tiempos:
        await ctx.send("⏳ " + tiempos[objeto])
    else:
        await ctx.send("No tengo ese dato todavía 🌱")
@bot.command()
async def reto(ctx):
    retos = [
        "Hoy intenta no usar plástico de un solo uso 🚫",
        "Separa la basura reciclable en tu casa ♻️",
        "Apaga los dispositivos que no uses 🔌",
        "Riega plantas con agua reutilizada 🌿"
    ]
    await ctx.send("💪 Reto ecológico del día: " + random.choice(retos))
# ---------- EJECUCIÓN ----------
bot.run("MTQ2MzMwNDg1ODY2Nzk3NDk2MA.G6eJ_E.Z6AgIQn0nyXRTRQivY9N6kB8Ji7tFvI1K019KM")