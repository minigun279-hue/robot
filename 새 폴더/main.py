import discord
from discord.ext import commands
import os
import asyncio

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("봇 실행 완료")

async def load():
    for file in os.listdir("./cogs"):
        if file.endswith(".py") and file != "utils.py":
            await bot.load_extension(f"cogs.{file[:-3]}")

async def main():
    async with bot:
        await load()
        await bot.start("MTQ4NjM3Nzc4MjE5MDgwNTA1Mg.GRNuYH.N8G6INEAF7JVKdwHA8ftZUuD_HPy1vcE5VFxUs")

asyncio.run(main())