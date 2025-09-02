from telethon import TelegramClient, events
from flask import Flask
from threading import Thread
import asyncio
import random
import time

# Telegram API bilgileri
api_id = 5547163
api_hash = "a7690c69d61807ca1d680351362922c7"

client = TelegramClient("myuserbot", api_id, api_hash)

print("Userbot başlatılıyor...")

# --- KOMUTLAR ---

@client.on(events.NewMessage(pattern="!merhaba"))
async def handler(event):
    msg = await event.respond("Düşünüyorum... 🤔")
    await asyncio.sleep(1.5)
    await msg.edit("Merhaba! Ben userbotum 😊")

@client.on(events.NewMessage(pattern="!asena"))
async def asena_handler(event):
    msg = await event.respond("Bekle...")
    await asyncio.sleep(1)
    await msg.edit("Tanrı Türkü korusun Asena 🐺")

# Herkesi etiketleme
@client.on(events.NewMessage(pattern="!etiketle"))
async def mention_all(event):
    if not event.is_group:
        await event.reply("Bu komut sadece gruplarda kullanılabilir!")
        return

    args = event.raw_text.split(" ", 1)
    message = args[1] if len(args) > 1 else "Selam millet!"

    chat = await event.get_input_chat()
    participants = await client.get_participants(chat)

    text = ""
    for user in participants:
        text += f"[{user.first_name}](tg://user?id={user.id}) "

    msg = await event.respond("Kişiler etiketleniyor...")
    await asyncio.sleep(2)
    await msg.edit(f"{message}\n\n{text}")

# Zar atma oyunu
@client.on(events.NewMessage(pattern="!zar"))
async def dice_game(event):
    zar = random.randint(1, 6)
    msg = await event.respond("🎲 Zar atılıyor...")
    await asyncio.sleep(1.5)
    await msg.edit(f"🎲 Zar sonucu: **{zar}**")

# Yazı tura oyunu
@client.on(events.NewMessage(pattern="!yazıtura"))
async def coin_toss(event):
    sonuc = random.choice(["Yazı 🪙", "Tura 🪙"])
    msg = await event.respond("🪙 Para atılıyor...")
    await asyncio.sleep(1.5)
    await msg.edit(f"Sonuç: **{sonuc}**")

# Rastgele şaka
jokes = [
    "Bilgisayar neden hep üşür? Çünkü çok fazla pencere açar. 😂",
    "Benimle dalga geçme, ben modemim, sinirlerimi bozma! 🤣",
    "Kediler neden bilgisayardan korkar? Çünkü fare var! 🐭"
]

@client.on(events.NewMessage(pattern="!şaka"))
async def tell_joke(event):
    joke = random.choice(jokes)
    msg = await event.respond("Bir şaka düşünüyorum... 🤔")
    await asyncio.sleep(2)
    await msg.edit(joke)

# --- FLASK KEEP ALIVE ---
app = Flask('')

@app.route('/')
def home():
    return "Userbot aktif!"

def run():
    app.run(host='0.0.0.0', port=8080)

t = Thread(target=run)
t.start()

# --- USERBOT BAŞLAT ---
async def start_bot():
    await client.start()
    print("Userbot çalışıyor...")
    await client.run_until_disconnected()

loop = asyncio.get_event_loop()
loop.run_until_complete(start_bot())
