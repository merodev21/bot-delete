import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# الكلمات الممنوعة
banned_words = ["شوب", "بيع", "شراء", "سعر", "ثمن",
                "shop", "sell", "buy", "price", "cost"]

@bot.event
async def on_ready():
    print(f"✅ البوت شغال: {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    for word in banned_words:
        if word in message.content.lower():
            try:
                await message.delete()
                await message.channel.send(f"🚫 الكلمة ممنوعة يا {message.author.mention}", delete_after=5)
            except discord.Forbidden:
                print("❌ ما عندي صلاحية لمسح الرسائل.")
            break

    await bot.process_commands(message)

bot.run(os.getenv("MTQwMzkwMDk3OTg0OTQ2NTkxOA.GuXCfl.HioNh_48ecYfvv8nczA3A7Et40fs6BwT2rf_pE "))
