import datetime

class SecurityMixin:
    def jalankan_firewall(self):
        print(f"[SECURITY] {datetime.datetime.now()} - Firewall aktif.")

    def enkripsi_koneksi(self):
        print(f"[SECURITY] Jalur data dienkripsi menggunakan SSL/TLS")

class LoggingMixin:
    def catat_log(self, pesan):
        waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[AUDIT LOG] [{waktu}] : {pesan}")