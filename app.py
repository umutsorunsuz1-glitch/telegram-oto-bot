import os
import time
import threading
import requests
from flask import Flask

# --- AYARLARINIZI BURAYA YAZIN ---
BOT_TOKEN = "8844705084:AAHP9PoZggTDAMC3T4CzS-0grguYdvMVbP0"
CHAT_ID = "-1004477371738"
SANIYE = 3  # Kaç saniyede bir mesaj atılsın?

# Alt alta yazdığınız her satır sırayla ayrı mesaj olarak gider
MESAJLAR = """
anana atlı süvari
kılıcıyla dalar1m xd
anan1n gözlerine xd
kaynar sular dökeceğim
anan1n burun
deliklerine akıtacağım xd
anan1n am1na xd
zebel mührü basar1m xd
anan1n am1na xd
fare kapanı atar1m xdxd
anan1n çenesine
hook 4tay1m xd
anan1n am1na xd
4n4n1n gözünü ç1kar1r1m xd
anana growth iğnes1 basar1mxd
"""
# ---------------------------------

app = Flask(__name__)

@app.route('/')
def ana_sayfa():
    return "Bot 7/24 aktif calisiyor!"

def mesaj_gonderici():
    satirlar = [s.strip() for s in MESAJLAR.strip().splitlines() if s.strip()]
    sira = 0
    while True:
        if satirlar:
            mesaj = satirlar[sira % len(satirlar)]
            sira += 1
            host = "api.telegram.org"
            url = f"https://{host}/bot{BOT_TOKEN}/sendMessage"
            try:
                requests.get(url, params={"chat_id": CHAT_ID, "text": mesaj}, timeout=10)
            except Exception as e:
                print("Hata:", e)
        time.sleep(SANIYE)

if __name__ == "__main__":
    threading.Thread(target=mesaj_gonderici, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
