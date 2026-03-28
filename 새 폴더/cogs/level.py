from discord.ext import commands
from .utils import load, save, get_user
import random

class Level(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message):

        if message.author.bot:
            return

        data = load()
        user = get_user(data, message.author.id)

        xp_gain = random.randint(5, 15)
        user["xp"] += xp_gain

        need = user["level"] * 100

        if user["xp"] >= need:
            user["xp"] = 0
            user["level"] += 1
            user["money"] += 500

            await message.channel.send(
                f"🎉 {message.author.mention} 레벨업! Lv.{user['level']}"
            )

        save(data)

    @commands.command()
    async def 레벨(self, ctx):
        data = load()
        user = get_user(data, ctx.author.id)

        await ctx.send(
            f"Lv.{user['level']} | XP {user['xp']}/{user['level']*100}"
        )

async def setup(bot):
    await bot.add_cog(Level(bot))