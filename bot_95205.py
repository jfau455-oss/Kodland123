import discord
import os
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.event
async def on_message_edit(before, after):
    before_content = before.content
    kanal = before.channel
    await kanal.send('Wiadomość została edytowana!')
    await kanal.send('Treść wiadomości przed edycją: ' + before_content)

@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć, jestem bot{bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def mem(ctx):
     await ctx.send('Źła komenda jak chcesz mema programistycznego to komenda: $mem_pro')
     await ctx.send('Jak chcesz mema bez przypisanej grupy to komenda: $mem_bzgr')

@bot.command()
async def mem_bzgr(ctx):
    images = os.listdir('ima_bez_grupy')
    img_name = random.choice(images)
    with open(f'ima_bez_grupy/{img_name}', 'rb') as f:
                picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def mem_pro(ctx):
    images = os.listdir('ima_programistyczny')
    img_name = random.choice(images)
    with open(f'ima_programistyczny/{img_name}', 'rb') as f:
                picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def bye(ctx):
     await ctx.send('Do zobaczenia następnym razem użytkowniku. Żegna się Bot Kodland 2503')
    
bot.run("TAJNY TOKEN IDZIE TUTEJ!")
