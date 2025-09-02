from telethon import TelegramClient, events
from flask import Flask
from threading import Thread
import asyncio

# Telegram API bilgileri
api_id = 5547163
api_hash = "a7690c69d61807ca1d680351362922c7"

client = TelegramClient("myuserbot", api_id, api_hash)

print("Userbot başlatılıyor...")  # CMD'de görünür


# Komut örnekleri
@client.on(events.NewMessage(pattern="!merhaba"))
async def handler(event):
    await event.reply("Merhaba! Ben userbotum 😊")


@client.on(events.NewMessage(pattern="!asena"))
async def asena_handler(event):
    await event.reply("Tanrı Türkü korusun Asena 🐺")


# Flask Keep-Alive sunucusu
app = Flask('')


@app.route('/')
def home():
    return "Userbot aktif!"


def run():
    app.run(host='0.0.0.0', port=8080)


# Keep-alive sunucuyu başlat
t = Thread(target=run)
t.start()


# Userbot başlat
async def start_bot():
    await client.start()
    print("Userbot çalışıyor...")
    await client.run_until_disconnected()


# Asyncio event loop ile başlat
loop = asyncio.get_event_loop()
loop.run_until_complete(start_bot())
