import socket
import json
from datetime import datetime

# Kontrol edilecek hedef servis ve IP/Port listesi
HEDEFLER = [
    {"tanim": "Google DNS", "ip": "8.8.8.8", "port": 53},
    {"tanim": "Cloudflare DNS", "ip": "1.1.1.1", "port": 53},
    {"tanim": "Yerel RDP", "ip": "127.0.0.1", "port": 3389},
    {"tanim": "Yerel Web (HTTP)", "ip": "127.0.0.1", "port": 80}
]

def port_test_et(ip, port, timeout=2):
    try:
        soket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        soket.settimeout(timeout)
        sonuc = soket.connect_ex((ip, port))
        soket.close()
        return sonuc == 0  # 0 dönerse port açık/erişilebilir demektir
    except Exception:
        return False

def izleme_baslat():
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rapor = {
        "tarama_zamani": zaman,
        "sonuclar": []
    }
    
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
        
    # Sonuçları JSON raporuna dök
    with open("port_raporu.json", "w", encoding="utf-8") as f:
        json.dump(rapor, f, indent=4, ensure_ascii=False)
        
    print("\nSonuçlar 'port_raporu.json' dosyasına kaydedildi.")

if __name__ == "__main__":
    izleme_baslat()