from abc import ABC, abstractmethod

class ServerAsset(ABC):
    def __init__(self, nama, ip):
        self.nama = nama
        self.__ip_address = ip
        self.__status = "siaga"
        self.__log_history = [] # menyimpan riwayat internal aset    

    def get_ip(self):
        print(f"\n[SECURITY] Mencoba mengakses IP Address: {self.nama}")
        password_input = input("Masukkan Password Admin: ")

        # .strip() ini biar kalau kamu gak sengaja kepencet spasi, tetap aman
        if password_input.strip() == "rahasia123":
            print("akses di terima password benar")
            # ENKAPSULASI: Memanggil variabel private dari dalam kelas
            return f"IP Address {self.nama} adalah: {self.__ip_address}"
        else:
            print("Password salah")
            return "Error: Autentikasi Gagal."

        return "Error: Autentikasi Gagal. Akses diblokir karena terlalu banyak percobaan salah."
    
    def update_status(self, status_baru):
        self.__status = status_baru
        print(f"[SISTEM] Status {self.nama} Status diperbarui ke {status_baru}")

    def tampilkan_info(self):
        print("="*40)
        print(f"LAPORAN ASET: {self.nama}")
        print("="*40)
        print(f"{'ID lokasi':15}: {id(self)}")
        print(f"{'Detail Aset':15}: {self.nama}")
        print(f"{'IP Address':15}: {self.__ip_address}")
        print(f"{'Status':15}: {self.__status}")
        print("="*40)

    @abstractmethod
    def cek_keamanan(self):
        """Setiap anak kelas wajib mendefinisikan standar keamananya sendiri"""
        pass