import mysql.connector
from mysql.connector import Error
from config import Config
import datetime

class Database:
    """Kelas untuk mengelola koneksi database"""
    
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        """Membuat koneksi ke database"""
        try:
            self.connection = mysql.connector.connect(
                host=Config.DB_HOST,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME,
                port=Config.DB_PORT
            )
            
            if self.connection.is_connected():
                print(f"✓ Terhubung ke database: {Config.DB_NAME}")
                return True
                
        except Error as e:
            print(f"✗ Gagal terhubung ke database: {e}")
            return False
    
    def execute_query(self, query, params=None, fetch=False):
        """Menjalankan query SQL"""
        cursor = None
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
        
            cursor = self.connection.cursor(dictionary=True)
        
            if query.strip().upper().startswith('INSERT'):
                print(f"[QUERY DEBUG] INSERT query: {query[:100]}...")
                if params:
                    print(f"[QUERY DEBUG] INSERT params: {params}")
        
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
        
            if fetch:
                result = cursor.fetchall()
                print(f"[QUERY DEBUG] SELECT returned {len(result)} rows")
            else:
                self.connection.commit()
                result = cursor.rowcount  
                print(f"[QUERY DEBUG] Query executed, rows affected: {result}")
            
                if query.strip().upper().startswith('INSERT'):
                    last_id = cursor.lastrowid
                    print(f"[QUERY DEBUG] Last insert ID: {last_id}")
                    return True if result > 0 else False
        
            cursor.close()
            return result
        
        except mysql.connector.Error as e:
            print(f"✗ MySQL Error: {e}")
            print(f"  Error code: {e.errno}")
            print(f"  SQL State: {e.sqlstate}")
        
            if e.errno == 1062: 
                print("  ⚠ Data duplicate - mungkin sudah tersimpan")
                return True  
            if self.connection:
                try:
                    self.connection.rollback()
                    print("  ↻ Rollback executed")
                except:
                    pass
        
            return False 
        
        except Exception as e:
            print(f"✗ General Error: {e}")
            import traceback
            traceback.print_exc()
            return False
        
        finally:
            if cursor:
                cursor.close()
    
    # ========== METHOD UNTUK PASIEN ==========
    def tambah_pasien(self, id_pasien, nama, umur, jenis_kelamin, alamat, no_telepon):
        """Menambahkan pasien baru"""
        query = """
            INSERT INTO pasien (id_pasien, nama, umur, jenis_kelamin, alamat, no_telepon)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (id_pasien, nama, umur, jenis_kelamin, alamat, no_telepon)
    
        print(f"\n[DB] Menyimpan pasien: {nama} (ID: {id_pasien})")
    
        try:
            success = self.execute_query(query, params)
        
            if success:
                print(f"[DB] ✓ Pasien berhasil disimpan")
                return True
            else:
                print("[DB] ✗ Gagal menyimpan pasien")
                return False
            
        except Exception as e:
            print(f"[DB] ✗ Exception: {e}")
            return False
    
    def get_semua_pasien(self):
        """Mendapatkan semua pasien"""
        query = "SELECT * FROM pasien ORDER BY id_pasien"
        result = self.execute_query(query, fetch=True)
    
        if result is None:
            print("[DB] Warning: get_semua_pasien returned None")
            return []
    
        return result
    
    def cari_pasien(self, keyword):
        """Mencari pasien berdasarkan nama atau ID"""
        query = """
            SELECT * FROM pasien 
            WHERE nama LIKE %s OR id_pasien LIKE %s
            ORDER BY nama
        """
        params = (f"%{keyword}%", f"%{keyword}%")
        return self.execute_query(query, params, fetch=True)
    
    # ========== METHOD UNTUK DOKTER ==========
    def get_semua_dokter(self):
        """Mendapatkan semua dokter"""
        query = "SELECT * FROM dokter ORDER BY nama"
        return self.execute_query(query, fetch=True)
    
    # ========== METHOD UNTUK KUNJUNGAN LENGKAP ==========
    def tambah_kunjungan_lengkap(self, id_pasien, id_dokter, keluhan, diagnosa, 
                                 resep, biaya, status_pembayaran="Belum Lunas"):
        """Menambahkan data kunjungan lengkap"""
        query = """
            INSERT INTO kunjungan 
            (id_pasien, id_dokter, keluhan, diagnosa, resep, biaya, status_pembayaran)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (id_pasien, id_dokter, keluhan, diagnosa, resep, biaya, status_pembayaran)
        return self.execute_query(query, params)
    
    def get_kunjungan_by_pasien(self, id_pasien, status_pembayaran=None):
        """Mendapatkan kunjungan berdasarkan pasien"""
        if status_pembayaran:
            query = """
                SELECT k.*, p.nama as nama_pasien, d.nama as nama_dokter, d.spesialisasi
                FROM kunjungan k
                JOIN pasien p ON k.id_pasien = p.id_pasien
                JOIN dokter d ON k.id_dokter = d.id_dokter
                WHERE k.id_pasien = %s AND k.status_pembayaran = %s
                ORDER BY k.tanggal DESC
            """
            params = (id_pasien, status_pembayaran)
        else:
            query = """
                SELECT k.*, p.nama as nama_pasien, d.nama as nama_dokter, d.spesialisasi
                FROM kunjungan k
                JOIN pasien p ON k.id_pasien = p.id_pasien
                JOIN dokter d ON k.id_dokter = d.id_dokter
                WHERE k.id_pasien = %s
                ORDER BY k.tanggal DESC
            """
            params = (id_pasien,)
        return self.execute_query(query, params, fetch=True)
    
    def get_kunjungan_belum_lunas(self):
        """Mendapatkan semua kunjungan yang belum lunas"""
        query = """
            SELECT k.*, p.nama as nama_pasien, d.nama as nama_dokter
            FROM kunjungan k
            JOIN pasien p ON k.id_pasien = p.id_pasien
            JOIN dokter d ON k.id_dokter = d.id_dokter
            WHERE k.status_pembayaran != 'Lunas'
            ORDER BY k.tanggal DESC
        """
        return self.execute_query(query, fetch=True)
    
    def get_detail_kunjungan(self, id_kunjungan):
        """Mendapatkan detail kunjungan"""
        query = """
            SELECT k.*, p.nama as nama_pasien, p.alamat, p.no_telepon,
                   d.nama as nama_dokter, d.spesialisasi
            FROM kunjungan k
            JOIN pasien p ON k.id_pasien = p.id_pasien
            JOIN dokter d ON k.id_dokter = d.id_dokter
            WHERE k.id_kunjungan = %s
        """
        params = (id_kunjungan,)
        result = self.execute_query(query, params, fetch=True)
        return result[0] if result else None
    
    # ========== METHOD UNTUK PEMBAYARAN ==========
    def tambah_pembayaran(self, id_kunjungan, jumlah_bayar, metode_pembayaran):
        """Menambahkan pembayaran"""
        query = """
            INSERT INTO pembayaran (id_kunjungan, jumlah_bayar, metode_pembayaran)
            VALUES (%s, %s, %s)
        """
        params = (id_kunjungan, jumlah_bayar, metode_pembayaran)
        result = self.execute_query(query, params)
        
        if result:
            self._update_status_kunjungan(id_kunjungan, jumlah_bayar)
        return result
    
    def _update_status_kunjungan(self, id_kunjungan, jumlah_bayar):
        """Update status kunjungan setelah pembayaran"""
        query_total = """
            SELECT SUM(jumlah_bayar) as total_bayar
            FROM pembayaran
            WHERE id_kunjungan = %s
        """
        params_total = (id_kunjungan,)
        result = self.execute_query(query_total, params_total, fetch=True)
        
        if result and result[0]['total_bayar']:
            total_bayar = result[0]['total_bayar']
            
            query_biaya = "SELECT biaya FROM kunjungan WHERE id_kunjungan = %s"
            biaya_result = self.execute_query(query_biaya, (id_kunjungan,), fetch=True)
            
            if biaya_result and biaya_result[0]['biaya']:
                biaya = biaya_result[0]['biaya']
                
                status = "Lunas" if total_bayar >= biaya else "DP"
                
                query_update = """
                    UPDATE kunjungan 
                    SET status_pembayaran = %s
                    WHERE id_kunjungan = %s
                """
                self.execute_query(query_update, (status, id_kunjungan))
    
    def get_pembayaran_by_kunjungan(self, id_kunjungan):
        """Mendapatkan riwayat pembayaran untuk kunjungan"""
        query = """
            SELECT * FROM pembayaran
            WHERE id_kunjungan = %s
            ORDER BY tanggal_bayar
        """
        params = (id_kunjungan,)
        return self.execute_query(query, params, fetch=True)
    
    def get_total_pembayaran_harian(self, tanggal=None):
        """Mendapatkan total pembayaran harian"""
        if not tanggal:
            tanggal = datetime.datetime.now().strftime("%Y-%m-%d")
        
        query = """
            SELECT 
                DATE(tanggal_bayar) as tanggal,
                COUNT(*) as jumlah_transaksi,
                SUM(jumlah_bayar) as total_pembayaran
            FROM pembayaran
            WHERE DATE(tanggal_bayar) = %s
            GROUP BY DATE(tanggal_bayar)
        """
        params = (tanggal,)
        return self.execute_query(query, params, fetch=True)
    
    def get_total_sudah_dibayar(self, id_kunjungan):
        """Mendapatkan total yang sudah dibayar untuk kunjungan"""
        query = """
            SELECT COALESCE(SUM(jumlah_bayar), 0) as total_bayar
            FROM pembayaran
            WHERE id_kunjungan = %s
        """
        params = (id_kunjungan,)
        result = self.execute_query(query, params, fetch=True)
        return result[0]['total_bayar'] if result else 0
    
    # ========== METHOD UNTUK ANTRIAN ==========
    def tambah_antrian(self, jenis, id_pasien):
        """Menambahkan ke antrian"""
        query = """
            INSERT INTO antrian (jenis, id_pasien, status)
            VALUES (%s, %s, 'Menunggu')
        """
        params = (jenis, id_pasien)
        return self.execute_query(query, params)
    
    def get_antrian(self, jenis, status='Menunggu'):
        """Mendapatkan antrian berdasarkan jenis"""
        query = """
            SELECT a.*, p.nama as nama_pasien
            FROM antrian a
            JOIN pasien p ON a.id_pasien = p.id_pasien
            WHERE a.jenis = %s AND a.status = %s
            ORDER BY a.waktu_daftar
        """
        params = (jenis, status)
        return self.execute_query(query, params, fetch=True)
    
    def update_status_antrian(self, id_antrian, status):
        """Update status antrian"""
        query = "UPDATE antrian SET status = %s WHERE id_antrian = %s"
        params = (status, id_antrian)
        return self.execute_query(query, params)
    
    # ========== METHOD UNTUK LAPORAN ==========
    def get_statistik_harian(self):
        """Mendapatkan statistik harian"""
        query = """
            SELECT 
                DATE(tanggal) as tanggal,
                COUNT(*) as jumlah_pasien,
                SUM(biaya) as total_pendapatan
            FROM kunjungan
            GROUP BY DATE(tanggal)
            ORDER BY tanggal DESC
            LIMIT 7
        """
        return self.execute_query(query, fetch=True)
    
    def get_statistik_pembayaran(self, start_date=None, end_date=None):
        """Mendapatkan statistik pembayaran"""
        if not start_date:
            start_date = datetime.datetime.now().strftime("%Y-%m-01")
        if not end_date:
            end_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        query = """
            SELECT 
                DATE(p.tanggal_bayar) as tanggal,
                COUNT(DISTINCT p.id_kunjungan) as jumlah_kunjungan,
                SUM(p.jumlah_bayar) as total_pembayaran,
                COUNT(p.id_pembayaran) as jumlah_transaksi
            FROM pembayaran p
            JOIN kunjungan k ON p.id_kunjungan = k.id_kunjungan
            WHERE DATE(p.tanggal_bayar) BETWEEN %s AND %s
            GROUP BY DATE(p.tanggal_bayar)
            ORDER BY tanggal DESC
        """
        params = (start_date, end_date)
        return self.execute_query(query, params, fetch=True)
    
    def close(self):
        """Menutup koneksi database"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Koneksi database ditutup")


def get_pemeriksaan_awal_pasien(self, id_pasien):
    """Mendapatkan pemeriksaan awal pasien"""
    query = """
        SELECT * FROM pemeriksaan_awal 
        WHERE id_pasien = %s 
        ORDER BY tanggal DESC
        LIMIT 1
    """
    params = (id_pasien,)
    result = self.execute_query(query, params, fetch=True)
    return result[0] if result else None

def get_riwayat_pemeriksaan_pasien(self, id_pasien):
    """Mendapatkan riwayat pemeriksaan pasien"""
    query = """
        SELECT * FROM pemeriksaan_awal 
        WHERE id_pasien = %s 
        ORDER BY tanggal DESC
    """
    params = (id_pasien,)
    return self.execute_query(query, params, fetch=True) or []