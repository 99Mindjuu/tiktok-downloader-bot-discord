import discord
import requests
import os

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise ValueError("DISCORD_TOKEN belum diset di environment!")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot online sebagai {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!tiktok"):
        args = message.content.split(" ")

        if len(args) < 2:
            await message.reply(
                "❌ Kirim link TikTok!\nContoh:\n`!tiktok https://tiktok.com/...`"
            )
            return

        tiktok_url = args[1]
        await message.reply("⏳ Mengunduh video...")

        try:
            api_url = f"https://tikwm.com/api/?url={tiktok_url}"
            response = requests.get(api_url).json()
            video_url = response["data"]["play"]

            await message.channel.send(
                content="✅ Video tanpa watermark:",
                file=discord.File.from_url(video_url)
            )

        except Exception as e:
            await message.reply("❌ Gagal download video.")
            print(e)

client.run(TOKEN)
