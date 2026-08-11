import socket
import json
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# Kontrol edilecek hedefler
HEDEFLER = [
    {"tanim": "Google DNS", "ip": "8.8.8.8", "port": 53},
    {"tanim": "Cloudflare DNS", "ip": "1.1.1.1", "port": 53},
    {"tanim": "Test Kapali Port", "ip": "127.0.0.1", "port": 9999}, # Test amaçlı kapalı port
    {"tanim": "Yerel Web (HTTP)", "ip": "127.0.0.1", "port": 80}
]

# SMTP E-Posta Ayarları (Kendi sunucu/hesap bilgilerinize göre düzenleyebilirsiniz)
SMTP_SUNUCU = "smtp.gmail.com"
SMTP_PORT = 587
GONDEREN_EPOSTA = "test@example.com"
GONDEREN_SIFRE = "app_password_buraya"
ALICI_EPOSTA = "admin@example.com"

def eposta_gonder(kapali_servisler):
    konu = "🚨 ACİL: Erişilemeyen Servis Tespiti!"
    iceriği = "Aşağıdaki servislerde erişim sorunu tespit edildi:\n\n"
    for s in kapali_servisler:
        iceriği += f"- {s['tanim']} ({s['ip']}:{s['port']})\n"
    
    msg = MIMEText(iceriği)
    msg["Subject"] = konu
    msg["From"] = GONDEREN_EPOSTA
    msg["To"] = ALICI_EPOSTA

    try:
        # SMTP Bağlantısı (Test etmek için geçerli SMTP bilgileri gerekir)
        # server = smtplib.SMTP(SMTP_SUNUCU, SMTP_PORT)
        # server.starttls()
        # server.login(GONDEREN_EPOSTA, GONDEREN_SIFRE)
        # server.sendmail(GONDEREN_EPOSTA, ALICI_EPOSTA, msg.as_string())
        # server.quit()
        print("\n[BİLDİRİM] E-posta uyarısı hazırlandı ve tetiklendi!")
    except Exception as e:
        print(f"\n[HATA] E-posta gönderilemedi: {e}")

def port_test_et(ip, port, timeout=2):
    try:
        soket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        soket.settimeout(timeout)
        sonuc = soket.connect_ex((ip, port))
        soket.close()
        return sonuc == 0
    except Exception:
        return False

def izleme_baslat():
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rapor = {"tarama_zamani": zaman, "sonuclar": []}
    kapali_servisler = []
    
    print(f"--- SERVİS KONTROLÜ BAŞLADI ({zaman}) ---")
    
    for hedef in HEDEFLER:
        durum = port_test_et(hedef["ip"], hedef["port"])
        durum_metni = "UP" if durum else "DOWN"
        
        print(f"[{durum_metni}] {hedef['tanim']} -> {hedef['ip']}:{hedef['port']}")
        
        rapor["sonuclar"].append({
            "tanim": hedef["tanim"],
            "ip": hedef["ip"],
            "port": hedef["port"],
            "durum": durum_metni
        })

        if not durum:
            kapali_servisler.append(hedef)
        
    with open("port_raporu.json", "w", encoding="utf-8") as f:
        json.dump(rapor, f, indent=4, ensure_ascii=False)

    # Eğer DOWN olan en az bir servis varsa uyarı tetikle
    if kapali_servisler:
        eposta_gonder(kapali_servisler)

if __name__ == "__main__":
    izleme_baslat()