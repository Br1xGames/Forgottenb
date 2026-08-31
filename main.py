# This example requires the 'message_content' privileged intents

import os
import discord
from discord.ext import commands
from aternosapi import AternosAPI

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send('pong')

@bot.command()
async def hello(ctx):
    await ctx.send("✅")
    aternos = AternosAPI("Jaklesuxx", "mcserver")

    # Get your server list and select the first one
    servers = aternos.list_servers()
    my_server = servers[0]

    # Start the server
    my_server.start()
    await ctx.send("Starting server 🙏🙏🙏😀😀😀😀")

bot.run(os.environ["DISCORD_TOKEN"])
