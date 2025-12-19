from datetime import datetime
from dataclasses import dataclass
from typing import Optional, Dict, Any
from models import Pasien, Dokter

@dataclass
class HasilPemeriksaanAwal:
    """Data Class untuk hasil pemeriksaan awal DENGAN GOLONGAN DARAH"""
    tensi_sistolik: int  
    tensi_diastolik: int 
    berat_badan: float    
    tinggi_badan: float   
    suhu_badan: float     
    detak_jantung: int    
    golongan_darah: str = "" 
    catatan: str = ""
    
    @property
    def tensi(self):
        return f"{self.tensi_sistolik}/{self.tensi_diastolik}"
    
    @property
    def bmi(self):
        """Menghitung BMI (Body Mass Index)"""
        if self.tinggi_badan > 0:
            tinggi_m = self.tinggi_badan / 100
            return self.berat_badan / (tinggi_m ** 2)
        return 0
    
    @property
    def kategori_bmi(self):
        """Menentukan kategori BMI"""
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 25:
            return "Normal"
        elif 25 <= bmi < 30:
            return "Overweight"
        else:
            return "Obese"
    
    @property
    def status_tensi(self):
        """Menentukan status tekanan darah"""
        if self.tensi_sistolik < 90 or self.tensi_diastolik < 60:
            return "Hipotensi (Rendah)"
        elif 90 <= self.tensi_sistolik < 120 and 60 <= self.tensi_diastolik < 80:
            return "Normal"
        elif 120 <= self.tensi_sistolik < 130 and self.tensi_diastolik < 80:
            return "Elevated"
        elif 130 <= self.tensi_sistolik < 140 or 80 <= self.tensi_diastolik < 90:
            return "Hipertensi Stage 1"
        else:
            return "Hipertensi Stage 2"
    
    def to_dict(self):
        """Convert ke dictionary untuk database"""
        return {
            'tensi_sistolik': self.tensi_sistolik,
            'tensi_diastolik': self.tensi_diastolik,
            'berat_badan': self.berat_badan,
            'tinggi_badan': self.tinggi_badan,
            'suhu_badan': self.suhu_badan,
            'detak_jantung': self.detak_jantung,
            'golongan_darah': self.golongan_darah,  
            'catatan': self.catatan,
            'bmi': self.bmi,
            'kategori_bmi': self.kategori_bmi,
            'status_tensi': self.status_tensi
        }

class PemeriksaanMedis:
    """Kelas utama untuk pemeriksaan medis"""
    
    def __init__(self, database):
        self.db = database
    
    def lakukan_pemeriksaan_awal(self, pasien: Pasien, 
                                tensi_sistolik: int, tensi_diastolik: int,
                                berat_badan: float, tinggi_badan: float,
                                suhu_badan: float = 36.5,
                                detak_jantung: int = 72,
                                golongan_darah: str = "",  
                                catatan: str = "") -> HasilPemeriksaanAwal:
        """Melakukan pemeriksaan awal DENGAN GOLONGAN DARAH"""
        
        print(f"\n[PEMERIKSAAN] Pemeriksaan awal untuk: {pasien.nama}")
        
        # Validasi input
        self._validasi_input_pemeriksaan(
            tensi_sistolik, tensi_diastolik, 
            berat_badan, tinggi_badan, 
            suhu_badan, detak_jantung,
            golongan_darah  
        )
        
        hasil = HasilPemeriksaanAwal(
            tensi_sistolik=tensi_sistolik,
            tensi_diastolik=tensi_diastolik,
            berat_badan=berat_badan,
            tinggi_badan=tinggi_badan,
            suhu_badan=suhu_badan,
            detak_jantung=detak_jantung,
            golongan_darah=golongan_darah,  
            catatan=catatan
        )
        
        self._simpan_pemeriksaan_awal(pasien, hasil)
        
        self._tampilkan_hasil_pemeriksaan(hasil)
        
        return hasil
    
    def _validasi_input_pemeriksaan(self, tensi_sistolik, tensi_diastolik,
                                   berat_badan, tinggi_badan, 
                                   suhu_badan, detak_jantung,
                                   golongan_darah=None): 
        """Validasi input pemeriksaan"""
        errors = []
        
        if not (50 <= tensi_sistolik <= 250):
            errors.append("Tensi sistolik tidak valid (50-250 mmHg)")
        if not (30 <= tensi_diastolik <= 150):
            errors.append("Tensi diastolik tidak valid (30-150 mmHg)")
        if not (2 <= berat_badan <= 300):
            errors.append("Berat badan tidak valid (2-300 kg)")
        if not (30 <= tinggi_badan <= 250):
            errors.append("Tinggi badan tidak valid (30-250 cm)")
        if not (35 <= suhu_badan <= 42):
            errors.append("Suhu badan tidak valid (35-42°C)")
        if not (30 <= detak_jantung <= 200):
            errors.append("Detak jantung tidak valid (30-200 bpm)")
        
        # Validasi golongan darah
        if golongan_darah and golongan_darah not in ['A', 'B', 'AB', 'O', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']:
            errors.append("Golongan darah tidak valid (contoh: A, B, AB, O, A+, B-, dll)")
        
        if errors:
            raise ValueError("; ".join(errors))
    
    def _simpan_pemeriksaan_awal(self, pasien: Pasien, hasil: HasilPemeriksaanAwal):
        """Menyimpan hasil pemeriksaan awal ke database DENGAN GOLONGAN DARAH"""
        query = """
            INSERT INTO pemeriksaan_awal 
            (id_pasien, tensi_sistolik, tensi_diastolik, berat_badan, 
             tinggi_badan, suhu_badan, detak_jantung, golongan_darah, catatan, bmi, kategori_bmi)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            pasien.id_person,
            hasil.tensi_sistolik,
            hasil.tensi_diastolik,
            hasil.berat_badan,
            hasil.tinggi_badan,
            hasil.suhu_badan,
            hasil.detak_jantung,
            hasil.golongan_darah, 
            hasil.catatan,
            hasil.bmi,
            hasil.kategori_bmi
        )
        
        return self.db.execute_query(query, params)
    
    def _tampilkan_hasil_pemeriksaan(self, hasil: HasilPemeriksaanAwal):
        """Menampilkan hasil pemeriksaan dengan format yang baik"""
        print("\n" + "="*50)
        print("HASIL PEMERIKSAAN AWAL")
        print("="*50)
        print(f"  Tekanan Darah   : {hasil.tensi} mmHg ({hasil.status_tensi})")
        print(f"  Berat Badan     : {hasil.berat_badan} kg")
        print(f"  Tinggi Badan    : {hasil.tinggi_badan} cm")
        print(f"  BMI             : {hasil.bmi:.1f} ({hasil.kategori_bmi})")
        print(f"  Suhu Badan      : {hasil.suhu_badan}°C")
        print(f"  Detak Jantung   : {hasil.detak_jantung} bpm")
        if hasil.golongan_darah:
            print(f"  Golongan Darah  : {hasil.golongan_darah}")
        if hasil.catatan:
            print(f"  Catatan         : {hasil.catatan}")
        print("="*50)