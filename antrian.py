from datetime import datetime
from enum import Enum
from models import Pasien

class StatusAntrian(Enum):
    """Enum untuk status antrian"""
    MENUNGGU = "Menunggu"
    DIPROSES = "Diproses"
    SELESAI = "Selesai"

class JenisAntrian(Enum):
    """Enum untuk jenis/jenis antrian"""
    PENDAFTARAN = "Pendaftaran"
    PEMERIKSAAN_AWAL = "Pemeriksaan Awal"
    PEMERIKSAAN_DOKTER = "Pemeriksaan Dokter"
    PEMBAYARAN = "Pembayaran"

class ItemAntrian:
    """Satu item dalam antrian (Encapsulation)"""
    
    def __init__(self, pasien: Pasien, jenis: JenisAntrian):
        self._pasien = pasien
        self._jenis = jenis
        self._status = StatusAntrian.MENUNGGU
        self._waktu_masuk = datetime.now()
        self._waktu_proses = None
        self._waktu_selesai = None
        self._nomor_antrian = self._generate_nomor()
    
    def _generate_nomor(self):
        """Generate nomor antrian otomatis"""
        return f"{self._jenis.value[:3]}-{self._waktu_masuk.strftime('%H%M%S')}"
    
    # Getter methods (Encapsulation)
    @property
    def pasien(self):
        return self._pasien
    
    @property
    def jenis(self):
        return self._jenis
    
    @property
    def status(self):
        return self._status
    
    @property
    def nomor_antrian(self):
        return self._nomor_antrian
    
    @property
    def waktu_masuk(self):
        return self._waktu_masuk
    
    @property
    def waktu_tunggu(self):
        if self._waktu_proses:
            return (self._waktu_proses - self._waktu_masuk).seconds // 60
        return (datetime.now() - self._waktu_masuk).seconds // 60
    
    # Business logic methods
    def proses(self):
        """Memulai proses antrian"""
        self._status = StatusAntrian.DIPROSES
        self._waktu_proses = datetime.now()
        return f"Antrian {self._nomor_antrian} sedang diproses"
    
    def selesai(self):
        """Menyelesaikan antrian"""
        self._status = StatusAntrian.SELESAI
        self._waktu_selesai = datetime.now()
        return f"Antrian {self._nomor_antrian} selesai"
    
    def get_info(self):
        """Polymorphism: method info untuk semua item"""
        return (f"Antrian {self._nomor_antrian}: {self._pasien.nama} "
                f"({self._jenis.value}) - {self._status.value}")

class SistemAntrian:
    """Kelas utama sistem antrian (Singleton Pattern)"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._antrian_aktif = {
                JenisAntrian.PENDAFTARAN: [],
                JenisAntrian.PEMERIKSAAN_AWAL: [],
                JenisAntrian.PEMERIKSAAN_DOKTER: [],
                JenisAntrian.PEMBAYARAN: []
            }
            self._riwayat_antrian = []
            self._initialized = True
    
    # ========== PUBLIC METHODS ==========
    
    def tambah_antrian(self, pasien: Pasien, jenis: JenisAntrian) -> ItemAntrian:
        """Menambah pasien ke antrian"""
        item = ItemAntrian(pasien, jenis)
        self._antrian_aktif[jenis].append(item)
        
        print(f"[ANTRIAN] Ditambahkan: {item.get_info()}")
        return item
    
    def pindah_antrian(self, pasien: Pasien, dari: JenisAntrian, ke: JenisAntrian) -> ItemAntrian:
        """Memindahkan pasien ke antrian berikutnya"""
        item_lama = self._cari_item_antrian(pasien, dari)
        if item_lama:
            item_lama.selesai()
            self._antrian_aktif[dari].remove(item_lama)
            self._riwayat_antrian.append(item_lama)
        
        return self.tambah_antrian(pasien, ke)
    
    def proses_selanjutnya(self, jenis: JenisAntrian) -> ItemAntrian:
        """Memproses antrian berikutnya berdasarkan jenis"""
        antrian = self._antrian_aktif[jenis]
        
        if not antrian:
            print(f"[ANTRIAN] Tidak ada antrian di {jenis.value}")
            return None
        
        item = antrian[0]
        item.proses()
        
        print(f"[ANTRIAN] Diproses: {item.get_info()}")
        return item
    
    def selesaikan_antrian(self, pasien: Pasien, jenis: JenisAntrian):
        """Menyelesaikan antrian pasien"""
        item = self._cari_item_antrian(pasien, jenis)
        if item:
            item.selesai()
            self._antrian_aktif[jenis].remove(item)
            self._riwayat_antrian.append(item)
            print(f"[ANTRIAN] Diselesaikan: {item.get_info()}")
    
    def get_status_antrian(self, jenis: JenisAntrian = None):
        """Mendapatkan status antrian"""
        if jenis:
            return {
                'jenis': jenis.value,
                'total': len(self._antrian_aktif[jenis]),
                'menunggu': len([i for i in self._antrian_aktif[jenis] 
                                if i.status == StatusAntrian.MENUNGGU]),
                'diproses': len([i for i in self._antrian_aktif[jenis] 
                                if i.status == StatusAntrian.DIPROSES]),
                'items': [i.get_info() for i in self._antrian_aktif[jenis]]
            }
        else:
            return {jenis.value: len(self._antrian_aktif[jenis]) 
                   for jenis in JenisAntrian}
    
    def get_antrian_pasien(self, pasien: Pasien):
        """Mendapatkan semua antrian aktif pasien"""
        result = []
        for jenis in JenisAntrian:
            for item in self._antrian_aktif[jenis]:
                if item.pasien.id_person == pasien.id_person:
                    result.append({
                        'jenis': jenis.value,
                        'status': item.status.value,
                        'nomor': item.nomor_antrian,
                        'waktu_tunggu': item.waktu_tunggu
                    })
        return result
    
    def get_statistik_harian(self):
        """Mendapatkan statistik antrian hari ini"""
        today = datetime.now().date()
        hari_ini = [item for item in self._riwayat_antrian 
                   if item.waktu_masuk.date() == today]
        
        return {
            'total': len(hari_ini),
            'selesai': len([i for i in hari_ini 
                          if i.status == StatusAntrian.SELESAI]),
            'per_jenis': {jenis.value: len([i for i in hari_ini 
                                          if i.jenis == jenis])
                         for jenis in JenisAntrian},
            'waktu_tunggu_rata': (
                sum(i.waktu_tunggu for i in hari_ini) / len(hari_ini) 
                if hari_ini else 0
            )
        }
    
    # ========== PRIVATE METHODS ==========
    
    def _cari_item_antrian(self, pasien: Pasien, jenis: JenisAntrian):
        """Mencari item antrian berdasarkan pasien dan jenis"""
        for item in self._antrian_aktif[jenis]:
            if item.pasien.id_person == pasien.id_person:
                return item
        return None
    
    def reset_harian(self):
        """Reset sistem antrian (dijalankan tiap hari)"""
        for jenis in JenisAntrian:
            for item in self._antrian_aktif[jenis]:
                item.selesai()
                self._riwayat_antrian.append(item)
            self._antrian_aktif[jenis].clear()
        
        print("[ANTRIAN] Sistem antrian direset untuk hari baru")

# ========== TEST CODE ==========
if __name__ == "__main__":
    print("="*60)
    print("TEST SISTEM ANTRIAN")
    print("="*60)
    
    from models import Pasien
    pasien1 = Pasien("P001", "John Doe", 30, "Laki-laki")
    pasien2 = Pasien("P002", "Jane Doe", 25, "Perempuan")
    
    sistem = SistemAntrian()
    
    print("\n1. Menambah antrian...")
    antrian1 = sistem.tambah_antrian(pasien1, JenisAntrian.PENDAFTARAN)
    antrian2 = sistem.tambah_antrian(pasien2, JenisAntrian.PENDAFTARAN)
    
    print("\n2. Status antrian:")
    status = sistem.get_status_antrian()
    for jenis, jumlah in status.items():
        print(f"   {jenis}: {jumlah} antrian")
    
    print("\n3. Memproses antrian...")
    diproses = sistem.proses_selanjutnya(JenisAntrian.PENDAFTARAN)
    print(f"   Sedang diproses: {diproses.get_info()}")
    
    print("\n4. Memindahkan ke antrian berikutnya...")
    sistem.pindah_antrian(pasien1, JenisAntrian.PENDAFTARAN, 
                         JenisAntrian.PEMERIKSAAN_AWAL)
    
    print("\n5. Statistik antrian pasien:")
    antrian_pasien = sistem.get_antrian_pasien(pasien1)
    for antrian in antrian_pasien:
        print(f"   {antrian['jenis']}: {antrian['status']} "
              f"(tunggu: {antrian['waktu_tunggu']} menit)")
    
    print("\n" + "="*60)
    print("TEST SELESAI")