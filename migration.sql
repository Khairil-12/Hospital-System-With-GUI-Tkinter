CREATE DATABASE IF NOT EXISTS rumah_sakit_db;
USE rumah_sakit_db;

-- ==================== TABEL PASIEN ====================
CREATE TABLE IF NOT EXISTS pasien (
    id_pasien VARCHAR(10) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    umur INT,
    jenis_kelamin ENUM('Laki-laki', 'Perempuan'),
    alamat TEXT,
    no_telepon VARCHAR(15),
    tanggal_daftar TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==================== TABEL DOKTER ====================
CREATE TABLE IF NOT EXISTS dokter (
    id_dokter VARCHAR(10) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    spesialisasi VARCHAR(50),
    no_telepon VARCHAR(15)
);

--- ==================== TABEL KUNJUNGAN ====================
CREATE TABLE kunjungan (
    id_kunjungan INT PRIMARY KEY AUTO_INCREMENT,
    id_pasien VARCHAR(10) NOT NULL,
    id_dokter VARCHAR(10) NOT NULL,
    keluhan TEXT,
    diagnosa TEXT,
    resep TEXT,
    biaya DECIMAL(12,2) NOT NULL DEFAULT 0,
    status_pembayaran ENUM('Belum Lunas', 'DP', 'Lunas') DEFAULT 'Belum Lunas',
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien) ON DELETE CASCADE,
    FOREIGN KEY (id_dokter) REFERENCES dokter(id_dokter) ON DELETE CASCADE
);

-- ==================== TABEL ANTRIAN ====================
CREATE TABLE IF NOT EXISTS antrian (
    id_antrian INT PRIMARY KEY AUTO_INCREMENT,
    jenis ENUM('Pendaftaran', 'Pemeriksaan', 'Dokter', 'Pembayaran'),
    id_pasien VARCHAR(10),
    status ENUM('Menunggu', 'Diproses', 'Selesai') DEFAULT 'Menunggu',
    waktu_daftar TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien)
);

-- ========== TABEL PEMBAYARAN ==========
CREATE TABLE IF NOT EXISTS pembayaran (
    id_pembayaran INT PRIMARY KEY AUTO_INCREMENT,
    id_kunjungan INT NOT NULL,
    jumlah_bayar DECIMAL(12,2) NOT NULL,
    metode_pembayaran ENUM('Tunai', 'Transfer', 'Debit', 'Kredit') DEFAULT 'Tunai',
    tanggal_bayar TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_kunjungan) REFERENCES kunjungan(id_kunjungan) ON DELETE CASCADE
);

-- ========== TABEL PEMERIKSAAN AWAL ==========
CREATE TABLE IF NOT EXISTS pemeriksaan_awal (
    id_pemeriksaan INT PRIMARY KEY AUTO_INCREMENT,
    id_pasien VARCHAR(10) NOT NULL,
    tensi_sistolik INT,
    tensi_diastolik INT,
    berat_badan DECIMAL(5,2),
    tinggi_badan DECIMAL(5,2),
    suhu_badan DECIMAL(3,1),
    detak_jantung INT,
    golongan_darah VARCHAR(5),  
    catatan TEXT,
    bmi DECIMAL(4,2),
    kategori_bmi VARCHAR(20),
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_pasien) REFERENCES pasien(id_pasien) ON DELETE CASCADE
);

-- ========== DATA SAMPLE DOKTER ==========
INSERT IGNORE INTO dokter (id_dokter, nama, spesialisasi, no_telepon) VALUES
('D001', 'Dr. Ahmad Santoso', 'Umum', '0811111111'),
('D002', 'Dr. Siti Nurhaliza', 'Umum', '0822222222'),
('D003', 'Dr. Budi Raharjo', 'Gigi', '0833333333'),
('D004', 'Dr. Maya Sari', 'Kandungan', '0844444444');