from discord.ext import commands
from .utils import load, save, get_user

class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def 돈(self, ctx):
        data = load()
        user = get_user(data, ctx.author.id)

        await ctx.send(f"💰 {user['money']}원")

    @commands.command()
    async def 출석(self, ctx):
        data = load()
        user = get_user(data, ctx.author.id)

        user["money"] += 100000
        save(data)

        await ctx.send("출석 완료 +100000원")

async def setup(bot):
    await bot.add_cog(Economy(bot))