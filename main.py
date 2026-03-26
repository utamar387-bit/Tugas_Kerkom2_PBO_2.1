from server_type import (
    WebServer, DatabaseServer,
    CacheServer, BackupServer,
    MonitoringServer, LoadBalancerServer
)

class AdminUser:
    def __init__(self, nama):
        self.nama = nama

    def tampilkan(self):
        print(f"[ADMIN] Admin aktif: {self.nama}")


class AuditSystem:
    def __init__(self):
        self.logs = []

    def tambah_log(self, pesan):
        self.logs.append(pesan)
        print(f"[AUDIT SISTEM] {pesan}")

    def tampilkan_log(self):
        print("\n=== LOG SISTEM ===")
        for log in self.logs:
            print(log)


class Notifikasi:
    def kirim(self, pesan):
        print(f"[NOTIFIKASI] {pesan}")

class AssetNotFoundError(Exception):
    def __init__(self, pesan="Error: Aset tidak ditemukan!"):
        super().__init__(pesan)

class VaultManager:
    def __init__(self, admin_name):
        self.admin = admin_name
        self.__list_server = []  

    def tambah_server(self, server):
        self.__list_server.append(server)
        print(f"Aset {server.nama} berhasil ditambahkan oleh {self.admin}.")

    def hapus_server(self, nama_target):
        for s in self.__list_server:
            if s.nama == nama_target:
                self.__list_server.remove(s)
                print(f"Aset {nama_target} berhasil dihapus.")
                return
        print(f"Aset {nama_target} tidak ditemukan.")

    def lihat_semua_aset(self):
        print(f"\n=== INVENTARIS CYBER-VAULT (Admin: {self.admin}) ===")
        if not self.__list_server:
            print("Vault Kosong.")
        else:
            # Menggunakan enumerate untuk membuat nomor urut otomatis
            for nomor, s in enumerate(self.__list_server, start=1):
                print(f"\n[{nomor}] ---------------------------------")
                s.tampilkan_info()
                s.cek_keamanan()


if __name__ == "__main__":
    # --- 1. INISIALISASI SISTEM ---
    admin = AdminUser("kelompok2")
    admin.tampilkan()

    audit = AuditSystem()
    notif = Notifikasi()
    manager = VaultManager("kelompok2")

    # --- 2. PEMBUATAN OBJEK SERVER ---
    srv_web = WebServer("Web-Core", "192.168.1.1", "example.com", 1000)
    srv_db = DatabaseServer("DB-Student", "10.0.0.1", "PostgreSQL", 500)
    srv_cache = CacheServer("Cache-1", "10.0.0.2", 256)
    srv_backup = BackupServer("Backup-1", "10.0.0.3", "Harian")
    srv_monitor = MonitoringServer("Monitor-1", "10.0.0.4", "Prometheus")
    srv_lb = LoadBalancerServer("LB-1", "10.0.0.5", "Round Robin")

    # --- 3. REGISTRASI SERVER ---
    print("\n[PROSES PENDAFTARAN SERVER]")
    for s in [srv_web, srv_db, srv_cache, srv_backup, srv_monitor, srv_lb]:
        manager.tambah_server(s)
        audit.tambah_log(f"{s.nama} ditambahkan ke dalam Vault")
    
    notif.kirim("Semua server berhasil didaftarkan!")
    manager.lihat_semua_aset()

    # --- 4. UJI HAPUS & NOTIFIKASI ---
    print("\n[UJI HAPUS SERVER]")
    manager.hapus_server("DB-Student")
    notif.kirim("Server DB-Student telah dihapus dari sistem")
    audit.tambah_log("DB-Student dihapus")

    # Tampilkan sisa server setelah dihapus
    manager.lihat_semua_aset()

    # --- 5. TAMPILKAN LOG AUDIT ---
    print("\n[LOG AUDIT SISTEM]")
    audit.tampilkan_log()

    # --- 6. DEMO ENKAPSULASI & PASSWORD ---
    print("\n[UJI KEAMANAN IP DENGAN PASSWORD]")
    # Memanggil fungsi yang wajib diisi password
    hasil_ip = srv_web.get_ip()
    print(hasil_ip)