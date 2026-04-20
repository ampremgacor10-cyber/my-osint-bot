import telebot
import requests

# Masukin Token Bot lu di sini
TOKEN = '8616347314:AAEeW2JplQPBBqt3wqXReP1Eb0WYOIKjfbM'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    guide = (
        "〔 Void Leonon - OSINT System 〕\n\n"
        "Cara Pakai:\n"
        "1. Kirim Username (Contoh: agus123) -> Buat cari sosmed.\n"
        "2. Kirim 'find [Nama]' (Contoh: find Agus Setiawan) -> Buat cari Tgl Lahir & Kerja.\n"
        "3. Kirim Email -> Buat cek kebocoran data."
    )
    bot.reply_to(message, guide)

@bot.message_handler(func=lambda m: True)
def handle_all(message):
    data = message.text.strip()
    
    # 1. FITUR DEEP SEARCH (Dorking Tanggal Lahir / Pekerjaan)
    if data.lower().startswith("find "):
        name = data[5:].strip()
        bot.send_message(message.chat.id, f"🔍 Mencari data untuk: {name}...")
        
        dork_report = (
            f"〔 Deep Search Result: {name} 〕\n\n"
            f"📌 Cari Tgl Lahir (FB):\nhttps://www.google.com/search?q=site:facebook.com+\"{name}\"+intitle:\"berulang+tahun\"\n\n"
            f"💼 Cari Pekerjaan (LinkedIn):\nhttps://www.google.com/search?q=site:linkedin.com/in+\"{name}\"\n\n"
            f"🎓 Cari Data Kuliah (PDDIKTI):\nhttps://www.google.com/search?q=site:pddikti.kemdikbud.go.id+\"{name}\"\n\n"
            f"📄 Cari File PDF/Data (NIK/Alamat):\nhttps://www.google.com/search?q=filetype:pdf+OR+filetype:xlsx+\"{name}\""
        )
        bot.reply_to(message, dork_report)

    # 2. FITUR SCANNER SOSMED (Username)
    elif " " not in data and "@" not in data:
        bot.send_message(message.chat.id, f"[*] Scanning footprint untuk: {data}...")
        
        platforms = {
            "Instagram": f"https://www.instagram.com/{data}/",
            "TikTok": f"https://www.tiktok.com/@{data}",
            "GitHub": f"https://github.com/{data}",
            "Pinterest": f"https://www.pinterest.com/{data}/"
        }
        
        results = []
        for name, url in platforms.items():
            try:
                r = requests.get(url, timeout=5)
                if r.status_code == 200:
                    results.append(f"✅ {name}: {url}")
                else:
                    results.append(f"❌ {name}: Not Found")
            except:
                results.append(f"⚠️ {name}: Error Connection")
        
        bot.reply_to(message, "\n".join(results))

    # 3. FITUR EMAIL CHECK
    elif "@" in data:
        report = (
            f"📧 [Email OSINT: {data}]\n\n"
            f"- Cek Breach: https://haveibeenpwned.com/account/{data}\n"
            f"- Cek Profil Sosmed: https://epios.com/"
        )
        bot.reply_to(message, report)

print("[!] Bot OSINT jalan...")
bot.infinity_polling()
