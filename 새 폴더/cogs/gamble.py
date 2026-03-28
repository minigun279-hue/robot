import discord
from discord.ext import commands
import random
import json
import os

DATA_FILE = "money.json"

# ==============================
# ⭐ 운영자가 수정하는 설정
# ==============================

GAMBLE_COMMAND = "도박"   # ← 명령어 이름 바꾸기 가능

BASE_WIN_RATE = 0.45      # 기본 승률 (45%)
RANDOM_RANGE = 0.15       # 랜덤 변동폭 (±15%)

BONUS_EVENT_CHANCE = 0.05 # 잭팟 이벤트 확률
BANKRUPT_CHANCE = 0.02    # 대폭망 확률

# ==============================

def load_money():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_money(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


class Gambling(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # =====================================
    # 🎰 도박 명령어
    # =====================================
    @commands.command(name=GAMBLE_COMMAND)  # ← 명령어 변경 가능
    async def gamble(self, ctx, amount: int):

        data = load_money()
        user = str(ctx.author.id)

        if user not in data:
            data[user] = 1000  # 시작 자금

        if amount <= 0:
            return await ctx.send("금액 이상하게 입력함")

        if data[user] < amount:
            return await ctx.send("돈 부족")

        # =====================================
        # ⭐ 랜덤 확률 생성 시스템
        # =====================================

        # 기본 승률 ± 랜덤 변동
        win_rate = BASE_WIN_RATE + random.uniform(
            -RANDOM_RANGE, RANDOM_RANGE
        )

        # 확률 최소/최대 보호
        win_rate = max(0.1, min(0.9, win_rate))

        roll = random.random()

        # =====================================
        # 💀 대폭망 이벤트
        # =====================================
        if random.random() < BANKRUPT_CHANCE:
            data[user] = int(data[user] * 0.3)
            save_money(data)
            return await ctx.send("💀 시장붕괴!! 자산 70% 증발")

        # =====================================
        # 💰 잭팟 이벤트
        # =====================================
        if random.random() < BONUS_EVENT_CHANCE:
            win = amount * 5
            data[user] += win
            save_money(data)
            return await ctx.send(f"🎉 JACKPOT +{win}")

        # =====================================
        # 🎲 일반 도박 결과
        # =====================================
        if roll < win_rate:
            data[user] += amount
            result = f"✅ 승리! (+{amount})"
        else:
            data[user] -= amount
            result = f"❌ 패배 (-{amount})"

        save_money(data)

        await ctx.send(
            f"{result}\n"
            f"현재 승률: {round(win_rate*100,1)}%"
        )


async def setup(bot):
    await bot.add_cog(Gambling(bot))