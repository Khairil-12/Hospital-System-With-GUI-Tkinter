import sys
import os
from database import Database

# Tambahkan path ke direktori
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """Memeriksa dependencies"""
    try:
        import mysql.connector
        import tkinter
        print("✓ Dependencies OK")
        return True
    except ImportError as e:
        print(f"✗ Error: {e}")
        return False

def check_database():
    """Memeriksa koneksi database"""
    print("\n" + "="*50)
    print("SISTEM RUMAH SAKIT DIGITAL")
    print("="*50)
    
    print("\nMemeriksa koneksi database...")
    db = Database()
    
    if db.connection and db.connection.is_connected():
        try:
            cursor = db.connection.cursor()
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            table_names = [table[0] for table in tables]
            
            print(f"✓ Database terhubung")
            print(f"✓ Jumlah tabel: {len(tables)}")
            print(f"✓ Tabel yang ada: {', '.join(table_names)}")
            
            # Cek tabel penting
            required_tables = ['pasien', 'dokter', 'kunjungan', 'pembayaran']
            missing_tables = [t for t in required_tables if t not in table_names]
            
            if missing_tables:
                print(f"\n⚠ Tabel berikut belum ada: {', '.join(missing_tables)}")
                print("  Import file migration.sql ke phpMyAdmin")
                db.close()
                return False
            else:
                print("✓ Database siap digunakan")
                db.close()
                return True
                
        except Exception as e:
            print(f"✗ Error: {e}")
            db.close()
            return False
    else:
        print("✗ Gagal terhubung ke database")
        print("\nSOLUSI:")
        print("1. Pastikan XAMPP MySQL berjalan (lampu hijau)")
        print("2. Pastikan database 'rumah_sakit_db' sudah dibuat")
        print("3. Import file migration.sql ke phpMyAdmin")
        return False

def create_sample_data():
    """Buat data sample jika database kosong"""
    print("\nMemeriksa data sample...")
    db = Database()
    
    try:
        # Cek apakah ada pasien
        pasien = db.get_semua_pasien()
        if not pasien:
            print("⚠ Database kosong, membuat data sample...")
            
            # Tambah pasien sample
            db.tambah_pasien("P001", "Wildan akmal", 19, "Laki-laki", "Jl. Merdeka No. 123", "08123456789")
            db.tambah_pasien("P002", "Ananda listy", 20, "Perempuan", "Jl. Sudirman No. 45", "08234567890")
            db.tambah_pasien("P003", "Afif Niko", 22, "Laki-laki", "Jl. Gatot Subroto No. 67", "08345678901")
            
            print("✓ Data sample pasien berhasil dibuat")
        
        # Cek apakah ada dokter
        dokter = db.get_semua_dokter()
        if not dokter:
            print("⚠ Data dokter kosong...")
            print("  Tambahkan data dokter melalui tab Dokter di aplikasi")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"✗ Error membuat data sample: {e}")
        db.close()
        return False

def main():
    """Fungsi utama"""
    
    # Cek dependencies
    if not check_dependencies():
        print("\nInstall dependencies:")
        print("pip install mysql-connector-python")
        input("\nTekan Enter untuk keluar...")
        sys.exit(1)
    
    # Cek database
    if not check_database():
        input("\nTekan Enter untuk keluar...")
        sys.exit(1)
    
    create_sample_data()
    
    print("\n" + "="*50)
    print("MEMULAI APLIKASI...")
    print("="*50 + "\n")
    
    try:
        from gui import main as run_gui
        run_gui()
    except ImportError as e:
        print(f"✗ Import Error: {e}")
        print("\nPastikan semua file berikut ada:")
        print("1. config.py")
        print("2. models.py")
        print("3. database.py")
        print("4. gui.py")
        input("\nTekan Enter untuk keluar...")
    except Exception as e:
        print(f"✗ Error menjalankan aplikasi: {e}")
        import traceback
        traceback.print_exc()
        input("\nTekan Enter untuk keluar...")

if __name__ == "__main__":
    main()