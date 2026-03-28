import discord
from discord.ext import commands, tasks
import random
import json
import os

STOCK_FILE="stocks.json"

UPDATE_MINUTES = 10   # ⭐ 주식 변동 시간 (수정 가능)

def load():
    if not os.path.exists(STOCK_FILE):
        return {"market_trend":0}
    with open(STOCK_FILE,"r") as f:
        return json.load(f)

def save(data):
    with open(STOCK_FILE,"w") as f:
        json.dump(data,f,indent=4)


class Stocks(commands.Cog):

    def __init__(self,bot):
        self.bot=bot
        self.market.start()

    # ===================================
    # 📈 10분마다 시장 변화
    # ===================================
    @tasks.loop(minutes=UPDATE_MINUTES)
    async def market(self):

        data=load()

        # 시장 방향
        trend=random.uniform(-1,1)

        data["market_trend"]=trend

        # 이벤트 발생
        event=random.random()

        if event <0.05:
            data["event"]="💥 회사 파산"
            trend=-1

        elif event <0.10:
            data["event"]="🚀 호재 뉴스"
            trend=1

        else:
            data["event"]="일반 변동"

        data["market_trend"]=trend

        save(data)

    # ===============================
    # 📊 시장 확인
    # ===============================
    @commands.command(name="시장")
    async def market_status(self,ctx):

        data=load()

        await ctx.send(
            f"시장 흐름: {round(data['market_trend'],2)}\n"
            f"뉴스: {data.get('event','없음')}"
        )


async def setup(bot):
    await bot.add_cog(Stocks(bot))