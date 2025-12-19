from abc import ABC, abstractmethod

# ========== KELAS ABSTRAK ==========
class Person(ABC):
    """Kelas abstrak untuk orang"""
    def __init__(self, id_person, nama):
        self._id_person = id_person
        self._nama = nama
    
    @abstractmethod
    def get_info(self):
        pass
    
    @property
    def id_person(self):
        return self._id_person
    
    @property
    def nama(self):
        return self._nama
    
    @nama.setter
    def nama(self, value):
        self._nama = value

# ========== KELAS PASIEN ==========
class Pasien(Person):
    """Kelas untuk pasien - PASTIKAN ADA DI SINI"""
    def __init__(self, id_pasien, nama, umur, jenis_kelamin, alamat="", no_telepon=""):
        super().__init__(id_pasien, nama)
        
        self._umur = umur
        self._jenis_kelamin = jenis_kelamin
        self._alamat = alamat
        self._no_telepon = no_telepon
        self._riwayat = [] 
    
    def get_info(self):
        """Implementasi abstract method"""
        return f"{self._nama} ({self._umur} tahun, {self._jenis_kelamin})"
    
    def tambah_riwayat(self, riwayat):
        """Menambah riwayat kunjungan"""
        self._riwayat.append(riwayat)
    
    @property
    def umur(self):
        return self._umur
    
    @property
    def jenis_kelamin(self):
        return self._jenis_kelamin
    
    @property
    def alamat(self):
        return self._alamat
    
    @property
    def no_telepon(self):
        return self._no_telepon
    
    @property
    def riwayat(self):
        return self._riwayat

# ========== KELAS DOKTER ==========
class Dokter(Person):
    """Kelas untuk dokter"""
    def __init__(self, id_dokter, nama, spesialisasi, no_telepon=""):
        super().__init__(id_dokter, nama)
        self._spesialisasi = spesialisasi
        self._no_telepon = no_telepon
    
    def get_info(self):
        return f"Dr. {self._nama} - {self._spesialisasi}"
    
    @property
    def spesialisasi(self):
        return self._spesialisasi
    
    @property
    def no_telepon(self):
        return self._no_telepon
    
# ========== KELAS KUNJUNGAN & PEMBAYARAN ==========
class Kunjungan:
    """Kelas untuk kunjungan pasien"""
    def __init__(self, id_kunjungan, pasien: Pasien, dokter: Dokter, 
                 keluhan, diagnosa, resep, biaya, tanggal, status_pembayaran="Belum Lunas"):
        self._id_kunjungan = id_kunjungan
        self._pasien = pasien
        self._dokter = dokter
        self._keluhan = keluhan
        self._diagnosa = diagnosa
        self._resep = resep
        self._biaya = biaya
        self._tanggal = tanggal
        self._status_pembayaran = status_pembayaran
    
    @property
    def id_kunjungan(self):
        return self._id_kunjungan
    
    @property
    def pasien(self):
        return self._pasien
    
    @property
    def dokter(self):
        return self._dokter
    
    def get_info(self):
        return f"Kunjungan {self._id_kunjungan}: {self._pasien.nama} - {self._diagnosa[:50]}..."

class Pembayaran:
    """Kelas untuk pembayaran"""
    def __init__(self, id_pembayaran, kunjungan: Kunjungan, 
                 jumlah_bayar, metode_pembayaran, tanggal_bayar):
        self._id_pembayaran = id_pembayaran
        self._kunjungan = kunjungan
        self._jumlah_bayar = jumlah_bayar
        self._metode_pembayaran = metode_pembayaran
        self._tanggal_bayar = tanggal_bayar
    
    @property
    def sisa_bayar(self):
        return self._kunjungan._biaya - self._jumlah_bayar
    
    @property
    def status(self):
        if self.sisa_bayar <= 0:
            return "Lunas"
        elif self._jumlah_bayar > 0:
            return "DP"
        else:
            return "Belum Bayar"
    
    def get_info(self):
        return f"Pembayaran {self._id_pembayaran}: {self._kunjungan.pasien.nama} - Rp {self._jumlah_bayar:,}"

# ========== KELAS SISTEM ==========
class SistemRumahSakit:
    """Kelas utama sistem rumah sakit"""
    
    def __init__(self, database):
        self.db = database
        self.pasien_aktif = None
        self.dokter_aktif = None
    
    def daftar_pasien_baru(self, nama, umur, jenis_kelamin, alamat, no_telepon):
        """Mendaftarkan pasien baru - VERSI SIMPLE & WORKING"""
        print(f"\n[SYSTEM] === START: Daftar Pasien Baru ===")
        print(f"  Nama: {nama}")
        print(f"  Umur: {umur}")
        print(f"  Jenis Kelamin: {jenis_kelamin}")
        
        try:
            # 1. Generate ID pasien
            semua_pasien = self.db.get_semua_pasien()
            
            if semua_pasien is None:
                semua_pasien = []
                print("  [INFO] Database kosong, mulai dari ID P001")
            
            print(f"  [INFO] Total pasien saat ini: {len(semua_pasien)}")
            
            max_id = 0
            for p in semua_pasien:
                if 'id_pasien' in p:
                    id_str = p['id_pasien']
                    if id_str and id_str.startswith('P'):
                        try:
                            num = int(id_str[1:])
                            if num > max_id:
                                max_id = num
                        except:
                            continue
            
            next_id_num = max_id + 1
            id_pasien = f"P{next_id_num:03d}"
            print(f"  [INFO] Generated ID: {id_pasien}")
            
            # 2. Buat objek Pasien
            print("  [INFO] Membuat objek Pasien...")
            pasien_obj = Pasien( 
                id_pasien=id_pasien,
                nama=nama,
                umur=umur,
                jenis_kelamin=jenis_kelamin,
                alamat=alamat,
                no_telepon=no_telepon
            )
            
            print(f"  [INFO] Objek Pasien dibuat: {pasien_obj.get_info()}")
            
            # 3. Simpan ke database
            print("  [INFO] Menyimpan ke database...")
            success = self.db.tambah_pasien(
                id_pasien, nama, umur, jenis_kelamin, alamat, no_telepon
            )
            
            if success:
                print(f"  [SUCCESS] Pasien berhasil didaftarkan!")
                print(f"           ID: {id_pasien}")
                print(f"           Nama: {nama}")
                return pasien_obj
            else:
                print("  [ERROR] Gagal menyimpan ke database")
                import time
                time.sleep(0.5)
                
                try:
                    import mysql.connector
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="",
                        database="rumah_sakit_db"
                    )
                    cursor = conn.cursor(dictionary=True)
                    cursor.execute("SELECT * FROM pasien WHERE id_pasien = %s", (id_pasien,))
                    result = cursor.fetchone()
                    cursor.close()
                    conn.close()
                    
                    if result:
                        print(f"  [VERIFIED] Data ditemukan di database!")
                        print(f"             Nama: {result['nama']}")
                        return pasien_obj
                    else:
                        return None
                        
                except Exception as e:
                    print(f"  [VERIFY ERROR] {e}")
                    return None
                    
        except Exception as e:
            print(f"  [EXCEPTION] Error di daftar_pasien_baru: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def cari_pasien(self, keyword):
        """Mencari pasien berdasarkan nama atau ID"""
        results = self.db.cari_pasien(keyword)
        pasien_list = []
        
        if results:
            for data in results:
                pasien = Pasien(
                    id_pasien=data['id_pasien'],
                    nama=data['nama'],
                    umur=data['umur'],
                    jenis_kelamin=data['jenis_kelamin'],
                    alamat=data.get('alamat', ''),
                    no_telepon=data.get('no_telepon', '')
                )
                pasien_list.append(pasien)
        
        return pasien_list
    
    def proses_antrian(self, jenis):
        """Memproses antrian"""
        antrian = self.db.get_antrian(jenis)
        if antrian and len(antrian) > 0:
            return antrian[0]
        return None