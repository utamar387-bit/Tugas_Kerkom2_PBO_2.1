from base_asset import ServerAsset
from security_mixin import SecurityMixin, LoggingMixin

class WebServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, domain, kapasitas_user):
        super().__init__(nama, ip)
        self.domain = domain
        self.kapasitas = kapasitas_user

    def cek_keamanan(self):
        print(f"Menganalisa domain: {self.domain}")
        self.jalankan_firewall()
        self.catat_log(f"Web Server {self.nama} aman.")

class DatabaseServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, db_engine, storage_gb):
        super().__init__(nama, ip)
        self.db_engine = db_engine
        self.storage = storage_gb

    def cek_keamanan(self):
        print(f"Scanning database: {self.db_engine}")
        self.enkripsi_koneksi()
        self.catat_log(f"Database {self.nama} diaudit.")

class CacheServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, cache_size):
        super().__init__(nama, ip)
        self.cache_size = cache_size

    def cek_keamanan(self):
        print(f"Cache size: {self.cache_size} MB")
        self.jalankan_firewall()
        self.catat_log(f"Cache Server {self.nama} aman.")

class BackupServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, backup_freq):
        super().__init__(nama, ip)
        self.backup_freq = backup_freq

    def cek_keamanan(self):
        print(f"Backup setiap: {self.backup_freq}")
        self.enkripsi_koneksi()
        self.catat_log(f"Backup Server {self.nama} siap.")

class MonitoringServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, tool):
        super().__init__(nama, ip)
        self.tool = tool

    def cek_keamanan(self):
        print(f"Monitoring menggunakan: {self.tool}")
        self.jalankan_firewall()
        self.catat_log(f"Monitoring Server aktif.")

class LoadBalancerServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, algorithm):
        super().__init__(nama, ip)
        self.algorithm = algorithm

    def cek_keamanan(self):
        print(f"Algoritma: {self.algorithm}")
        self.jalankan_firewall()
        self.catat_log(f"Load Balancer {self.nama} stabil.")