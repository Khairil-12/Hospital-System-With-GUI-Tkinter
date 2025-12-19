import tkinter as tk
from tkinter import ttk, messagebox
from models import SistemRumahSakit, Pasien, Dokter
from database import Database
import datetime

class HospitalGUI:
    """Kelas untuk GUI aplikasi"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Rumah Sakit Digital")
        self.root.geometry("1200x750")
        
        self.db = Database()
        self.sistem = SistemRumahSakit(self.db)
        
        self.setup_gui()
    
    def setup_gui(self):
        """Setup antarmuka GUI"""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.create_tab_pendaftaran()
        self.create_tab_pasien()
        self.create_tab_kunjungan()
        self.create_tab_pembayaran()
        self.create_tab_dokter()
        self.create_tab_laporan()
        
        self.status_bar = ttk.Label(
            self.root, 
            text="Sistem Rumah Sakit Digital - Siap",
            relief='sunken',
            anchor='w'
        )
        self.status_bar.pack(fill='x', padx=10, pady=5)
    
    def create_tab_pendaftaran(self):
        """Tab untuk pendaftaran pasien DENGAN PEMERIKSAAN AWAL"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Pendaftaran & Pemeriksaan")

        pendaftaran_notebook = ttk.Notebook(tab)
        pendaftaran_notebook.pack(fill='both', expand=True, padx=10, pady=10)
    
    # ========== SUB-TAB 1: DATA PRIBADI ==========
        data_tab = ttk.Frame(pendaftaran_notebook)
        pendaftaran_notebook.add(data_tab, text="Data Pribadi")
    
        form_frame = ttk.LabelFrame(data_tab, text="Data Pribadi Pasien", padding=20)
        form_frame.pack(fill='both', expand=True, padx=10, pady=10)
    
    # Input fields data pribadi (existing code tetap)
        ttk.Label(form_frame, text="Nama Lengkap:").grid(row=0, column=0, sticky='w', pady=5)
        self.nama_entry = ttk.Entry(form_frame, width=40)
        self.nama_entry.grid(row=0, column=1, pady=5, padx=5)
    
        ttk.Label(form_frame, text="Umur:").grid(row=1, column=0, sticky='w', pady=5)
        self.umur_entry = ttk.Entry(form_frame, width=10)
        self.umur_entry.grid(row=1, column=1, sticky='w', pady=5, padx=5)
    
        ttk.Label(form_frame, text="Jenis Kelamin:").grid(row=2, column=0, sticky='w', pady=5)
        self.jk_var = tk.StringVar(value="Laki-laki")
        ttk.Radiobutton(form_frame, text="Laki-laki", variable=self.jk_var, value="Laki-laki").grid(row=2, column=1, sticky='w', pady=5, padx=5)
        ttk.Radiobutton(form_frame, text="Perempuan", variable=self.jk_var, value="Perempuan").grid(row=2, column=1, sticky='w', pady=5, padx=100)
    
        ttk.Label(form_frame, text="Alamat:").grid(row=3, column=0, sticky='w', pady=5)
        self.alamat_text = tk.Text(form_frame, width=40, height=3)
        self.alamat_text.grid(row=3, column=1, pady=5, padx=5)
    
        ttk.Label(form_frame, text="No. Telepon:").grid(row=4, column=0, sticky='w', pady=5)
        self.telp_entry = ttk.Entry(form_frame, width=20)
        self.telp_entry.grid(row=4, column=1, sticky='w', pady=5, padx=5)
    
    # ========== SUB-TAB 2: PEMERIKSAAN AWAL ==========
        pemeriksaan_tab = ttk.Frame(pendaftaran_notebook)
        pendaftaran_notebook.add(pemeriksaan_tab, text="Pemeriksaan Awal")
    
        pemeriksaan_frame = ttk.LabelFrame(pemeriksaan_tab, text="Pemeriksaan Fisik Awal", padding=20)
        pemeriksaan_frame.pack(fill='both', expand=True, padx=10, pady=10)
    
    # Tekanan Darah
        ttk.Label(pemeriksaan_frame, text="Tekanan Darah:").grid(row=0, column=0, sticky='w', pady=5)
        tensi_frame = ttk.Frame(pemeriksaan_frame)
        tensi_frame.grid(row=0, column=1, sticky='w', pady=5)
    
        self.tensi_sys = ttk.Entry(tensi_frame, width=8)
        self.tensi_sys.pack(side='left')
        ttk.Label(tensi_frame, text="/").pack(side='left', padx=2)
        self.tensi_dia = ttk.Entry(tensi_frame, width=8)
        self.tensi_dia.pack(side='left')
        ttk.Label(tensi_frame, text="mmHg").pack(side='left', padx=5)
    
    # Berat & Tinggi Badan
        ttk.Label(pemeriksaan_frame, text="Berat Badan:").grid(row=1, column=0, sticky='w', pady=5)
        self.berat_badan = ttk.Entry(pemeriksaan_frame, width=10)
        self.berat_badan.grid(row=1, column=1, sticky='w', pady=5, padx=5)
        ttk.Label(pemeriksaan_frame, text="kg").grid(row=1, column=2, sticky='w', pady=5)
    
        ttk.Label(pemeriksaan_frame, text="Tinggi Badan:").grid(row=2, column=0, sticky='w', pady=5)
        self.tinggi_badan = ttk.Entry(pemeriksaan_frame, width=10)
        self.tinggi_badan.grid(row=2, column=1, sticky='w', pady=5, padx=5)
        ttk.Label(pemeriksaan_frame, text="cm").grid(row=2, column=2, sticky='w', pady=5)
    
    # Suhu & Detak Jantung
        ttk.Label(pemeriksaan_frame, text="Suhu Badan:").grid(row=3, column=0, sticky='w', pady=5)
        self.suhu_badan = ttk.Entry(pemeriksaan_frame, width=10)
        self.suhu_badan.grid(row=3, column=1, sticky='w', pady=5, padx=5)
        ttk.Label(pemeriksaan_frame, text="°C").grid(row=3, column=2, sticky='w', pady=5)
    
        ttk.Label(pemeriksaan_frame, text="Detak Jantung:").grid(row=4, column=0, sticky='w', pady=5)
        self.detak_jantung = ttk.Entry(pemeriksaan_frame, width=10)
        self.detak_jantung.grid(row=4, column=1, sticky='w', pady=5, padx=5)
        ttk.Label(pemeriksaan_frame, text="bpm").grid(row=4, column=2, sticky='w', pady=5)
    
    # Golongan Darah
        ttk.Label(pemeriksaan_frame, text="Golongan Darah:").grid(row=5, column=0, sticky='w', pady=5)
        self.golongan_darah = ttk.Combobox(pemeriksaan_frame, 
                                      values=["A", "B", "AB", "O", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
                                      width=10, state='readonly')
        self.golongan_darah.grid(row=5, column=1, sticky='w', pady=5, padx=5)
    
    # Catatan
        ttk.Label(pemeriksaan_frame, text="Catatan:").grid(row=6, column=0, sticky='nw', pady=5)
        self.catatan_pemeriksaan = tk.Text(pemeriksaan_frame, width=40, height=4)
        self.catatan_pemeriksaan.grid(row=6, column=1, sticky='w', pady=5, padx=5)
    
    # Tombol navigasi
        nav_frame = ttk.Frame(pemeriksaan_frame)
        nav_frame.grid(row=7, column=0, columnspan=3, pady=20)
    
        ttk.Button(nav_frame, text="← Kembali ke Data Pribadi", 
                command=lambda: pendaftaran_notebook.select(0)).pack(side='left', padx=5)
    
    # Tombol daftar di tab pemeriksaan juga
        ttk.Button(nav_frame, text="Daftarkan Pasien", 
                command=self.daftarkan_pasien_dengan_pemeriksaan).pack(side='left', padx=5)
    
    # Tombol di tab data pribadi
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
    
        ttk.Button(button_frame, text="Lanjut ke Pemeriksaan →", 
                command=lambda: pendaftaran_notebook.select(1)).pack(side='left', padx=5)
    
    # Frame daftar pasien
        list_frame = ttk.LabelFrame(tab, text="Daftar Pasien Terdaftar", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
    
    # Treeview 
        columns = ("ID", "Nama", "Umur", "JK", "Telepon", "Tanggal Daftar")
        self.pasien_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
    
        for col in columns:
            self.pasien_tree.heading(col, text=col)
            self.pasien_tree.column(col, width=100)
    
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.pasien_tree.yview)
        self.pasien_tree.configure(yscrollcommand=scrollbar.set)
    
        self.pasien_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
        self.load_data_pasien()
    
    def create_tab_pasien(self):
        """Tab untuk manajemen pasien yang LENGKAP"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Manajemen Pasien")
        
        # Container utama dengan 2 frame
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ========== FRAME KIRI: PENCARIAN & DETAIL ==========
        left_frame = ttk.LabelFrame(main_frame, text="Pencarian & Detail Pasien", padding=15)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Search box
        search_frame = ttk.Frame(left_frame)
        search_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Label(search_frame, text="Cari:").pack(side='left', padx=(0, 10))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side='left', padx=(0, 10))
        
        ttk.Button(search_frame, text="Cari", 
                   command=lambda: self.cari_pasien_gui(self.search_var.get())).pack(side='left', padx=(0, 10))
        ttk.Button(search_frame, text="Reset", 
                   command=self.reset_pencarian_pasien).pack(side='left')
        
        # Detail pasien
        detail_frame = ttk.LabelFrame(left_frame, text="Detail Pasien", padding=15)
        detail_frame.pack(fill='both', expand=True)
        
        # Fields detail
        detail_fields = [
            ("ID Pasien:", "id_detail"),
            ("Nama:", "nama_detail"),
            ("Umur:", "umur_detail"),
            ("JK:", "jk_detail"),
            ("Alamat:", "alamat_detail"),
            ("Telepon:", "telp_detail"),
            ("Tanggal Daftar:", "tgl_detail")
        ]
        
        self.detail_vars = {}
        for i, (label, key) in enumerate(detail_fields):
            ttk.Label(detail_frame, text=label, font=('Arial', 10, 'bold')).grid(
                row=i, column=0, sticky='w', pady=5, padx=(0, 10))
            
            if key == "alamat_detail":
                text_widget = tk.Text(detail_frame, height=3, width=30, state='disabled')
                text_widget.grid(row=i, column=1, sticky='w', pady=5)
                self.detail_vars[key] = text_widget
            else:
                var = tk.StringVar()
                entry = ttk.Entry(detail_frame, textvariable=var, state='readonly', width=30)
                entry.grid(row=i, column=1, sticky='w', pady=5)
                self.detail_vars[key] = var
        
        # Tombol aksi
        button_frame = ttk.Frame(detail_frame)
        button_frame.grid(row=len(detail_fields), column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Edit Pasien", 
                   command=self.edit_pasien, width=15).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Hapus Pasien", 
                   command=self.hapus_pasien, width=15).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Buat Kunjungan", 
                   command=self.buat_kunjungan, width=15).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Lihat Riwayat", 
                   command=self.lihat_riwayat, width=15).pack(side='left', padx=5)
        
        # ========== FRAME KANAN: DAFTAR PASIEN ==========
        right_frame = ttk.LabelFrame(main_frame, text="Daftar Pasien", padding=10)
        right_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        # Treeview
        columns = ("ID", "Nama", "Umur", "JK", "Telepon", "Alamat")
        self.pasien_management_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        # Set heading
        widths = [80, 150, 60, 60, 100, 150]
        for col, width in zip(columns, widths):
            self.pasien_management_tree.heading(col, text=col)
            self.pasien_management_tree.column(col, width=width)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient='vertical', 
                                command=self.pasien_management_tree.yview)
        self.pasien_management_tree.configure(yscrollcommand=scrollbar.set)
        
        self.pasien_management_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind double click
        self.pasien_management_tree.bind('<Double-1>', self.on_pasien_selected)
        
        # Load data awal
        self.load_pasien_management_data()
        
        # Status info
        info_label = ttk.Label(right_frame, 
                              text="Double klik pada pasien untuk melihat detail",
                              font=('Arial', 9, 'italic'))
        info_label.pack(side='bottom', pady=5)
    
    def create_tab_kunjungan(self):
        """Tab untuk manajemen kunjungan"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Kunjungan")
        
        # Container utama
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame kiri: Form kunjungan baru
        left_frame = ttk.LabelFrame(main_frame, text="Form Kunjungan Baru", padding=15)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Input fields untuk kunjungan
        ttk.Label(left_frame, text="ID Pasien:").grid(row=0, column=0, sticky='w', pady=5)
        self.id_pasien_kunjungan = ttk.Entry(left_frame, width=30)
        self.id_pasien_kunjungan.grid(row=0, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Button(left_frame, text="Cari Pasien", 
                   command=self.cari_pasien_untuk_kunjungan).grid(row=0, column=2, padx=10)
        
        ttk.Label(left_frame, text="Nama Pasien:").grid(row=1, column=0, sticky='w', pady=5)
        self.nama_pasien_kunjungan_var = tk.StringVar()
        ttk.Label(left_frame, textvariable=self.nama_pasien_kunjungan_var, 
                 relief='sunken', width=30).grid(row=1, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Label(left_frame, text="Dokter:").grid(row=2, column=0, sticky='w', pady=5)
        
        # Load dokter ke combobox
        dokter_data = self.db.get_semua_dokter()
        dokter_list = [f"{d['id_dokter']} - {d['nama']} ({d['spesialisasi']})" for d in dokter_data]
        
        self.dokter_kunjungan_combo = ttk.Combobox(left_frame, values=dokter_list, width=30)
        self.dokter_kunjungan_combo.grid(row=2, column=1, sticky='w', pady=5, padx=5)
        if dokter_list:
            self.dokter_kunjungan_combo.set(dokter_list[0])
        
        ttk.Label(left_frame, text="Keluhan:").grid(row=3, column=0, sticky='nw', pady=5)
        self.keluhan_kunjungan_text = tk.Text(left_frame, width=30, height=3)
        self.keluhan_kunjungan_text.grid(row=3, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Label(left_frame, text="Diagnosa:").grid(row=4, column=0, sticky='nw', pady=5)
        self.diagnosa_kunjungan_text = tk.Text(left_frame, width=30, height=3)
        self.diagnosa_kunjungan_text.grid(row=4, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Label(left_frame, text="Resep:").grid(row=5, column=0, sticky='nw', pady=5)
        self.resep_kunjungan_text = tk.Text(left_frame, width=30, height=4)
        self.resep_kunjungan_text.grid(row=5, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Label(left_frame, text="Biaya:").grid(row=6, column=0, sticky='w', pady=5)
        self.biaya_kunjungan_var = tk.StringVar()
        ttk.Entry(left_frame, textvariable=self.biaya_kunjungan_var, width=20).grid(row=6, column=1, sticky='w', pady=5, padx=5)
        
        # Tombol simpan kunjungan
        btn_frame = ttk.Frame(left_frame)
        btn_frame.grid(row=7, column=0, columnspan=3, pady=20)
        
        ttk.Button(btn_frame, text="Simpan Kunjungan", 
                   command=self.simpan_kunjungan, width=20).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Reset Form", 
                   command=self.reset_form_kunjungan, width=20).pack(side='left', padx=5)
        
        # Frame kanan: Daftar kunjungan belum lunas
        right_frame = ttk.LabelFrame(main_frame, text="Kunjungan Belum Lunas", padding=10)
        right_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        # Treeview kunjungan
        columns = ("ID", "Pasien", "Dokter", "Diagnosa", "Biaya", "Status")
        self.kunjungan_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        widths = [80, 120, 120, 150, 80, 80]
        for col, width in zip(columns, widths):
            self.kunjungan_tree.heading(col, text=col)
            self.kunjungan_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.kunjungan_tree.yview)
        self.kunjungan_tree.configure(yscrollcommand=scrollbar.set)
        
        self.kunjungan_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.kunjungan_tree.bind('<Double-1>', self.on_kunjungan_selected)
        
        self.load_kunjungan_belum_lunas()
        
        info_label = ttk.Label(right_frame, 
                              text="Double klik untuk melakukan pembayaran",
                              font=('Arial', 9, 'italic'))
        info_label.pack(side='bottom', pady=5)
    
    def create_tab_pembayaran(self):
        """Tab untuk manajemen pembayaran"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Pembayaran")
        
        # Frame atas: Form pembayaran
        top_frame = ttk.LabelFrame(tab, text="Form Pembayaran", padding=20)
        top_frame.pack(fill='x', padx=10, pady=10)
        
        # Input pembayaran
        ttk.Label(top_frame, text="ID Kunjungan:").grid(row=0, column=0, sticky='w', pady=5)
        self.pembayaran_id_kunjungan = ttk.Entry(top_frame, width=20)
        self.pembayaran_id_kunjungan.grid(row=0, column=1, sticky='w', pady=5, padx=5)
        
        ttk.Button(top_frame, text="Cari Kunjungan", 
                   command=self.cari_kunjungan_untuk_bayar).grid(row=0, column=2, padx=10)
        
        # Info kunjungan
        info_frame = ttk.Frame(top_frame)
        info_frame.grid(row=1, column=0, columnspan=3, sticky='w', pady=10)
        
        self.pembayaran_info_vars = {}
        info_fields = [
            ("Nama Pasien:", "nama_pasien_bayar"),
            ("Dokter:", "dokter_bayar"),
            ("Total Biaya:", "total_biaya_bayar"),
            ("Sudah Dibayar:", "sudah_dibayar_bayar"),
            ("Sisa:", "sisa_bayar_bayar"),
        ]
        
        for i, (label, key) in enumerate(info_fields):
            ttk.Label(info_frame, text=label, width=15, anchor='e').grid(row=i, column=0, sticky='w', pady=2)
            var = tk.StringVar()
            lbl = ttk.Label(info_frame, textvariable=var, width=30, relief='sunken')
            lbl.grid(row=i, column=1, sticky='w', pady=2, padx=5)
            self.pembayaran_info_vars[key] = var
        
        # Input pembayaran
        ttk.Label(top_frame, text="Jumlah Bayar:").grid(row=2, column=0, sticky='w', pady=10)
        self.jumlah_bayar_var = tk.StringVar()
        ttk.Entry(top_frame, textvariable=self.jumlah_bayar_var, width=20).grid(row=2, column=1, sticky='w', pady=10, padx=5)
        
        ttk.Label(top_frame, text="Metode:").grid(row=2, column=2, sticky='w', pady=10, padx=10)
        self.metode_bayar_var = tk.StringVar(value="Tunai")
        ttk.Combobox(top_frame, textvariable=self.metode_bayar_var, 
                    values=["Tunai", "Transfer", "Debit", "Kredit"], 
                    width=15).grid(row=2, column=3, sticky='w', pady=10)
        
        # Tombol
        btn_frame = ttk.Frame(top_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=20)
        
        ttk.Button(btn_frame, text="Proses Pembayaran", 
                   command=self.proses_pembayaran, width=20).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Cetak Struk", 
                   command=self.cetak_struk, width=20).pack(side='left', padx=5)
        
        # Frame bawah: Riwayat pembayaran hari ini
        bottom_frame = ttk.LabelFrame(tab, text="Riwayat Pembayaran Hari Ini", padding=10)
        bottom_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        columns = ("ID", "Kunjungan", "Pasien", "Jumlah", "Metode", "Waktu")
        self.riwayat_pembayaran_tree = ttk.Treeview(bottom_frame, columns=columns, show='headings', height=10)
        
        widths = [60, 80, 120, 100, 80, 120]
        for col, width in zip(columns, widths):
            self.riwayat_pembayaran_tree.heading(col, text=col)
            self.riwayat_pembayaran_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(bottom_frame, orient='vertical', 
                                command=self.riwayat_pembayaran_tree.yview)
        self.riwayat_pembayaran_tree.configure(yscrollcommand=scrollbar.set)
        
        self.riwayat_pembayaran_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load riwayat pembayaran
        self.load_riwayat_pembayaran_harian()
    
    def create_tab_dokter(self):
        """Tab untuk data dokter"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Dokter")
        
        # Frame daftar dokter
        frame = ttk.LabelFrame(tab, text="Daftar Dokter", padding=20)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Treeview dokter
        columns = ("ID", "Nama", "Spesialisasi", "Telepon")
        self.dokter_tree = ttk.Treeview(frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.dokter_tree.heading(col, text=col)
            self.dokter_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=self.dokter_tree.yview)
        self.dokter_tree.configure(yscrollcommand=scrollbar.set)
        
        self.dokter_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Load data dokter
        self.load_data_dokter()
    
    def create_tab_laporan(self):
        """Tab untuk laporan"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Laporan")
        
        # Notebook dalam tab (sub-tab)
        laporan_notebook = ttk.Notebook(tab)
        laporan_notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Sub-tab 1: Statistik harian
        stats_tab = ttk.Frame(laporan_notebook)
        laporan_notebook.add(stats_tab, text="Statistik Harian")
        
        stats_frame = ttk.LabelFrame(stats_tab, text="Statistik Kunjungan", padding=20)
        stats_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ("Tanggal", "Jumlah Pasien", "Total Pendapatan")
        self.stats_tree = ttk.Treeview(stats_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.stats_tree.heading(col, text=col)
            self.stats_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(stats_frame, orient='vertical', command=self.stats_tree.yview)
        self.stats_tree.configure(yscrollcommand=scrollbar.set)
        
        self.stats_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Sub-tab 2: Statistik pembayaran
        pembayaran_tab = ttk.Frame(laporan_notebook)
        laporan_notebook.add(pembayaran_tab, text="Statistik Pembayaran")
        
        pembayaran_frame = ttk.LabelFrame(pembayaran_tab, text="Statistik Pembayaran", padding=20)
        pembayaran_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns_pmb = ("Tanggal", "Jumlah Kunjungan", "Jumlah Transaksi", "Total Pembayaran")
        self.pembayaran_stats_tree = ttk.Treeview(pembayaran_frame, columns=columns_pmb, show='headings', height=10)
        
        for col in columns_pmb:
            self.pembayaran_stats_tree.heading(col, text=col)
            self.pembayaran_stats_tree.column(col, width=120)
        
        scrollbar2 = ttk.Scrollbar(pembayaran_frame, orient='vertical', command=self.pembayaran_stats_tree.yview)
        self.pembayaran_stats_tree.configure(yscrollcommand=scrollbar2.set)
        
        self.pembayaran_stats_tree.pack(side='left', fill='both', expand=True)
        scrollbar2.pack(side='right', fill='y')
        
        # Tombol refresh
        refresh_frame = ttk.Frame(tab)
        refresh_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(refresh_frame, text="Refresh Data", 
                   command=self.refresh_laporan).pack(side='right', padx=5)
        
        # Load statistik awal
        self.load_statistik()
        self.load_statistik_pembayaran()
    
    # ========== METHOD UNTUK PASIEN ==========
    def load_pasien_management_data(self):
        """Load data ke treeview manajemen pasien"""
        for item in self.pasien_management_tree.get_children():
            self.pasien_management_tree.delete(item)
        
        pasien_data = self.db.get_semua_pasien()
        if pasien_data:
            for pasien in pasien_data:
                # Potong alamat jika terlalu panjang
                alamat = pasien['alamat']
                if len(alamat) > 30:
                    alamat = alamat[:27] + "..."
                
                self.pasien_management_tree.insert('', 'end', values=(
                    pasien['id_pasien'],
                    pasien['nama'],
                    pasien['umur'],
                    pasien['jenis_kelamin'],
                    pasien['no_telepon'],
                    alamat
                ), tags=(pasien['id_pasien'],))
    
    def cari_pasien_gui(self, keyword):
        """Cari pasien dari GUI"""
        if not keyword:
            self.load_pasien_management_data()
            return
        
        for item in self.pasien_management_tree.get_children():
            self.pasien_management_tree.delete(item)
        
        hasil = self.db.cari_pasien(keyword)
        if hasil:
            for pasien in hasil:
                alamat = pasien['alamat']
                if len(alamat) > 30:
                    alamat = alamat[:27] + "..."
                
                self.pasien_management_tree.insert('', 'end', values=(
                    pasien['id_pasien'],
                    pasien['nama'],
                    pasien['umur'],
                    pasien['jenis_kelamin'],
                    pasien['no_telepon'],
                    alamat
                ))
            self.status_bar.config(text=f"Ditemukan {len(hasil)} pasien untuk '{keyword}'")
        else:
            self.status_bar.config(text=f"Tidak ditemukan pasien untuk '{keyword}'")
    
    def on_pasien_selected(self, event):
        """Ketika pasien dipilih dari treeview"""
        selection = self.pasien_management_tree.selection()
        if not selection:
            return
        
        item = selection[0]
        pasien_id = self.pasien_management_tree.item(item, 'values')[0]
        
        # Ambil detail pasien dari database
        query = "SELECT * FROM pasien WHERE id_pasien = %s"
        result = self.db.execute_query(query, (pasien_id,), fetch=True)
        
        if result and len(result) > 0:
            pasien = result[0]
            
            # Tampilkan di detail panel
            self.detail_vars['id_detail'].set(pasien['id_pasien'])
            self.detail_vars['nama_detail'].set(pasien['nama'])
            self.detail_vars['umur_detail'].set(str(pasien['umur']))
            self.detail_vars['jk_detail'].set(pasien['jenis_kelamin'])
            
            # Clear dan insert untuk text widget
            self.detail_vars['alamat_detail'].config(state='normal')
            self.detail_vars['alamat_detail'].delete("1.0", tk.END)
            self.detail_vars['alamat_detail'].insert("1.0", pasien['alamat'])
            self.detail_vars['alamat_detail'].config(state='disabled')
            
            self.detail_vars['telp_detail'].set(pasien['no_telepon'])
            self.detail_vars['tgl_detail'].set(str(pasien.get('tanggal_daftar', '-')))
            
            self.status_bar.config(text=f"Memilih pasien: {pasien['nama']}")
            
            # Simpan ID pasien yang sedang dipilih
            self.selected_pasien_id = pasien_id
    
    def reset_pencarian_pasien(self):
        """Reset pencarian"""
        self.search_var.set("")
        self.load_pasien_management_data()
        self.status_bar.config(text="Pencarian direset")
    
    def edit_pasien(self):
        """Edit data pasien"""
        if not hasattr(self, 'selected_pasien_id') or not self.selected_pasien_id:
            messagebox.showwarning("Peringatan", "Pilih pasien terlebih dahulu!")
            return
        
        # Buat popup edit
        self.create_edit_pasien_dialog()
    
    def hapus_pasien(self):
        """Hapus data pasien"""
        if not hasattr(self, 'selected_pasien_id') or not self.selected_pasien_id:
            messagebox.showwarning("Peringatan", "Pilih pasien terlebih dahulu!")
            return
        
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus",
            f"Apakah Anda yakin ingin menghapus pasien ini?\n"
            f"ID: {self.selected_pasien_id}"
        )
        
        if konfirmasi:
            try:
                query = "DELETE FROM pasien WHERE id_pasien = %s"
                result = self.db.execute_query(query, (self.selected_pasien_id,))
                
                if result:
                    messagebox.showinfo("Berhasil", "Pasien berhasil dihapus!")
                    self.load_pasien_management_data()
                    # Clear detail panel
                    for key, widget in self.detail_vars.items():
                        if isinstance(widget, tk.StringVar):
                            widget.set("")
                        elif isinstance(widget, tk.Text):
                            widget.config(state='normal')
                            widget.delete("1.0", tk.END)
                            widget.config(state='disabled')
                    self.selected_pasien_id = None
                    self.status_bar.config(text="Pasien berhasil dihapus")
                else:
                    messagebox.showerror("Error", "Gagal menghapus pasien!")
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
    
    def create_edit_pasien_dialog(self):
        """Buat dialog edit pasien"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Data Pasien")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Ambil data pasien saat ini
        query = "SELECT * FROM pasien WHERE id_pasien = %s"
        result = self.db.execute_query(query, (self.selected_pasien_id,), fetch=True)
        
        if not result:
            dialog.destroy()
            return
        
        pasien = result[0]
        
        # Frame form
        form_frame = ttk.Frame(dialog, padding=20)
        form_frame.pack(fill='both', expand=True)
        
        ttk.Label(form_frame, text=f"Edit Pasien: {self.selected_pasien_id}", 
                 font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Fields
        fields = [
            ("Nama:", "nama", pasien['nama']),
            ("Umur:", "umur", pasien['umur']),
            ("JK:", "jk", pasien['jenis_kelamin']),
            ("Alamat:", "alamat", pasien['alamat']),
            ("Telepon:", "telp", pasien['no_telepon'])
        ]
        
        entry_widgets = {}
        for i, (label, key, value) in enumerate(fields, start=1):
            ttk.Label(form_frame, text=label).grid(row=i, column=0, sticky='w', pady=5)
            
            if key == "alamat":
                text_widget = tk.Text(form_frame, height=4, width=30)
                text_widget.insert("1.0", value)
                text_widget.grid(row=i, column=1, pady=5, padx=5)
                entry_widgets[key] = text_widget
            elif key == "jk":
                var = tk.StringVar(value=value)
                frame = ttk.Frame(form_frame)
                frame.grid(row=i, column=1, sticky='w', pady=5, padx=5)
                ttk.Radiobutton(frame, text="Laki-laki", variable=var, value="Laki-laki").pack(side='left')
                ttk.Radiobutton(frame, text="Perempuan", variable=var, value="Perempuan").pack(side='left', padx=10)
                entry_widgets[key] = var
            else:
                var = tk.StringVar(value=str(value))
                entry = ttk.Entry(form_frame, textvariable=var, width=30)
                entry.grid(row=i, column=1, pady=5, padx=5)
                entry_widgets[key] = var
        
        def simpan_perubahan():
            """Simpan perubahan ke database"""
            try:
                # Ambil data dari form
                nama = entry_widgets['nama'].get() if isinstance(entry_widgets['nama'], tk.StringVar) else entry_widgets['nama']
                umur = int(entry_widgets['umur'].get()) if isinstance(entry_widgets['umur'], tk.StringVar) else entry_widgets['umur']
                jk = entry_widgets['jk'].get() if isinstance(entry_widgets['jk'], tk.StringVar) else entry_widgets['jk']
                alamat = entry_widgets['alamat'].get("1.0", tk.END).strip() if isinstance(entry_widgets['alamat'], tk.Text) else entry_widgets['alamat']
                telp = entry_widgets['telp'].get() if isinstance(entry_widgets['telp'], tk.StringVar) else entry_widgets['telp']
                
                # Validasi
                if not nama:
                    messagebox.showwarning("Peringatan", "Nama harus diisi!")
                    return
                
                # Update database
                query = """
                    UPDATE pasien 
                    SET nama = %s, umur = %s, jenis_kelamin = %s, 
                        alamat = %s, no_telepon = %s
                    WHERE id_pasien = %s
                """
                params = (nama, umur, jk, alamat, telp, self.selected_pasien_id)
                
                if self.db.execute_query(query, params):
                    messagebox.showinfo("Berhasil", "Data pasien berhasil diperbarui!")
                    dialog.destroy()
                    self.load_pasien_management_data()
                    self.on_pasien_selected(None)  # Refresh detail
                    self.status_bar.config(text=f"Data {nama} diperbarui")
                else:
                    messagebox.showerror("Error", "Gagal memperbarui data!")
            
            except ValueError:
                messagebox.showwarning("Peringatan", "Umur harus berupa angka!")
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
        
        # Tombol
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=len(fields)+1, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Simpan", command=simpan_perubahan, 
                  width=15).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Batal", command=dialog.destroy, 
                  width=15).pack(side='left', padx=5)
    
    def buat_kunjungan(self):
        """Buat kunjungan baru untuk pasien"""
        if not hasattr(self, 'selected_pasien_id') or not self.selected_pasien_id:
            messagebox.showwarning("Peringatan", "Pilih pasien terlebih dahulu!")
            return
        
        # Buka tab kunjungan dan isi ID pasien
        self.notebook.select(2) 
        self.id_pasien_kunjungan.delete(0, tk.END)
        self.id_pasien_kunjungan.insert(0, self.selected_pasien_id)
        
        # Cari data pasien
        self.cari_pasien_untuk_kunjungan()
    
    def lihat_riwayat(self):
        """Lihat riwayat kunjungan pasien"""
        if not hasattr(self, 'selected_pasien_id') or not self.selected_pasien_id:
            messagebox.showwarning("Peringatan", "Pilih pasien terlebih dahulu!")
            return
        
        # Ambil riwayat dari database
        riwayat = self.db.get_kunjungan_by_pasien(self.selected_pasien_id)
        
        if not riwayat:
            messagebox.showinfo("Info", "Pasien ini belum memiliki riwayat kunjungan.")
            return
        
        # Tampilkan dalam dialog
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Riwayat Kunjungan - {self.selected_pasien_id}")
        dialog.geometry("900x400")
        
        # Treeview riwayat
        columns = ("ID", "Tanggal", "Dokter", "Spesialisasi", "Diagnosa", "Biaya", "Status")
        tree = ttk.Treeview(dialog, columns=columns, show='headings', height=15)
        
        widths = [60, 100, 120, 100, 150, 80, 80]
        for col, width in zip(columns, widths):
            tree.heading(col, text=col)
            tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(dialog, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y')
        
        # Isi data
        for kunjungan in riwayat:
            tree.insert('', 'end', values=(
                kunjungan.get('id_kunjungan', '-'),
                kunjungan.get('tanggal', '-'),
                kunjungan.get('nama_dokter', '-'),
                kunjungan.get('spesialisasi', '-'),
                kunjungan.get('diagnosa', '-')[:50] + "..." if len(kunjungan.get('diagnosa', '')) > 50 else kunjungan.get('diagnosa', '-'),
                f"Rp {kunjungan.get('biaya', 0):,}",
                kunjungan.get('status_pembayaran', '-')
            ))
        
        # Total
        total_biaya = sum(k.get('biaya', 0) for k in riwayat)
        ttk.Label(dialog, text=f"Total Biaya Semua Kunjungan: Rp {total_biaya:,}",
                 font=('Arial', 10, 'bold')).pack(pady=10)
    
    # ========== METHOD UNTUK KUNJUNGAN ==========
    def cari_pasien_untuk_kunjungan(self):
        """Cari pasien untuk form kunjungan"""
        id_pasien = self.id_pasien_kunjungan.get().strip()
        if not id_pasien:
            messagebox.showwarning("Peringatan", "Masukkan ID Pasien terlebih dahulu!")
            return
        
        # Cari data pasien
        query = "SELECT * FROM pasien WHERE id_pasien = %s"
        result = self.db.execute_query(query, (id_pasien,), fetch=True)
        
        if result and len(result) > 0:
            pasien = result[0]
            self.nama_pasien_kunjungan_var.set(pasien['nama'])
            self.status_bar.config(text=f"Pasien ditemukan: {pasien['nama']}")
        else:
            self.nama_pasien_kunjungan_var.set("")
            messagebox.showerror("Error", f"Pasien dengan ID {id_pasien} tidak ditemukan!")
            self.status_bar.config(text=f"Pasien {id_pasien} tidak ditemukan")
    
    def simpan_kunjungan(self):
        """Simpan data kunjungan baru"""
        # Validasi
        id_pasien = self.id_pasien_kunjungan.get().strip()
        if not id_pasien:
            messagebox.showwarning("Peringatan", "ID Pasien harus diisi!")
            return
        
        dokter_text = self.dokter_kunjungan_combo.get()
        if not dokter_text:
            messagebox.showwarning("Peringatan", "Pilih dokter terlebih dahulu!")
            return
        
        # Parse ID dokter dari combobox
        id_dokter = dokter_text.split(" - ")[0]
        
        keluhan = self.keluhan_kunjungan_text.get("1.0", tk.END).strip()
        diagnosa = self.diagnosa_kunjungan_text.get("1.0", tk.END).strip()
        resep = self.resep_kunjungan_text.get("1.0", tk.END).strip()
        
        if not diagnosa:
            messagebox.showwarning("Peringatan", "Diagnosa harus diisi!")
            return
        
        try:
            biaya = float(self.biaya_kunjungan_var.get())
        except ValueError:
            messagebox.showwarning("Peringatan", "Biaya harus berupa angka!")
            return
        
        # Simpan ke database
        success = self.db.tambah_kunjungan_lengkap(
            id_pasien, id_dokter, keluhan, diagnosa, resep, biaya
        )
        
        if success:
            messagebox.showinfo("Berhasil", "Kunjungan berhasil disimpan!")
            self.reset_form_kunjungan()
            self.load_kunjungan_belum_lunas()
            self.status_bar.config(text=f"Kunjungan untuk pasien {id_pasien} disimpan")
        else:
            messagebox.showerror("Error", "Gagal menyimpan kunjungan!")
    
    def reset_form_kunjungan(self):
        """Reset form kunjungan"""
        self.id_pasien_kunjungan.delete(0, tk.END)
        self.nama_pasien_kunjungan_var.set("")
        self.keluhan_kunjungan_text.delete("1.0", tk.END)
        self.diagnosa_kunjungan_text.delete("1.0", tk.END)
        self.resep_kunjungan_text.delete("1.0", tk.END)
        self.biaya_kunjungan_var.set("")
        
        # Reset combobox ke default
        dokter_data = self.db.get_semua_dokter()
        if dokter_data:
            dokter_list = [f"{d['id_dokter']} - {d['nama']} ({d['spesialisasi']})" for d in dokter_data]
            self.dokter_kunjungan_combo['values'] = dokter_list
            if dokter_list:
                self.dokter_kunjungan_combo.set(dokter_list[0])
    
    def load_kunjungan_belum_lunas(self):
        """Load data kunjungan belum lunas"""
        for item in self.kunjungan_tree.get_children():
            self.kunjungan_tree.delete(item)
        
        kunjungan_data = self.db.get_kunjungan_belum_lunas()
        if kunjungan_data:
            for kunjungan in kunjungan_data:
                diagnosa = kunjungan.get('diagnosa', '')
                if len(diagnosa) > 30:
                    diagnosa = diagnosa[:27] + "..."
                
                self.kunjungan_tree.insert('', 'end', values=(
                    kunjungan.get('id_kunjungan', '-'),
                    kunjungan.get('nama_pasien', '-'),
                    kunjungan.get('nama_dokter', '-'),
                    diagnosa,
                    f"Rp {kunjungan.get('biaya', 0):,}",
                    kunjungan.get('status_pembayaran', '-')
                ), tags=(kunjungan.get('id_kunjungan'),))
    
    def on_kunjungan_selected(self, event):
        """Ketika kunjungan dipilih dari treeview"""
        selection = self.kunjungan_tree.selection()
        if not selection:
            return
        
        item = selection[0]
        id_kunjungan = self.kunjungan_tree.item(item, 'values')[0]
        
        # Buka tab pembayaran dan isi data
        self.notebook.select(3)  # Tab pembayaran (indeks 3)
        self.pembayaran_id_kunjungan.delete(0, tk.END)
        self.pembayaran_id_kunjungan.insert(0, id_kunjungan)
        
        # Cari data kunjungan
        self.cari_kunjungan_untuk_bayar()
    
    # ========== METHOD UNTUK PEMBAYARAN ==========
    def cari_kunjungan_untuk_bayar(self):
        """Cari kunjungan untuk pembayaran"""
        id_kunjungan = self.pembayaran_id_kunjungan.get().strip()
        if not id_kunjungan:
            messagebox.showwarning("Peringatan", "Masukkan ID Kunjungan terlebih dahulu!")
            return
        
        try:
            id_kunjungan = int(id_kunjungan)
        except ValueError:
            messagebox.showwarning("Peringatan", "ID Kunjungan harus berupa angka!")
            return
        
        # Ambil detail kunjungan
        kunjungan = self.db.get_detail_kunjungan(id_kunjungan)
        if not kunjungan:
            messagebox.showerror("Error", f"Kunjungan dengan ID {id_kunjungan} tidak ditemukan!")
            return
        
        # Hitung total yang sudah dibayar
        total_dibayar = self.db.get_total_sudah_dibayar(id_kunjungan)
        biaya = kunjungan.get('biaya', 0)
        sisa = biaya - total_dibayar
        
        # Tampilkan informasi
        self.pembayaran_info_vars['nama_pasien_bayar'].set(kunjungan.get('nama_pasien', '-'))
        self.pembayaran_info_vars['dokter_bayar'].set(kunjungan.get('nama_dokter', '-'))
        self.pembayaran_info_vars['total_biaya_bayar'].set(f"Rp {biaya:,}")
        self.pembayaran_info_vars['sudah_dibayar_bayar'].set(f"Rp {total_dibayar:,}")
        self.pembayaran_info_vars['sisa_bayar_bayar'].set(f"Rp {sisa:,}")
        
        self.status_bar.config(text=f"Kunjungan ditemukan: Pasien {kunjungan['nama_pasien']}")
        
        # Simpan data untuk proses pembayaran
        self.selected_kunjungan = kunjungan
        self.selected_kunjungan_id = id_kunjungan
    
    def proses_pembayaran(self):
        """Proses pembayaran"""
        if not hasattr(self, 'selected_kunjungan_id'):
            messagebox.showwarning("Peringatan", "Cari kunjungan terlebih dahulu!")
            return
        
        # Validasi jumlah bayar
        try:
            jumlah_bayar = float(self.jumlah_bayar_var.get())
            if jumlah_bayar <= 0:
                messagebox.showwarning("Peringatan", "Jumlah bayar harus lebih dari 0!")
                return
        except ValueError:
            messagebox.showwarning("Peringatan", "Jumlah bayar harus berupa angka!")
            return
        
        metode = self.metode_bayar_var.get()
        
        # Konfirmasi
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Pembayaran",
            f"Proses pembayaran sebesar Rp {jumlah_bayar:,}?\n"
            f"Metode: {metode}"
        )
        
        if konfirmasi:
            # Simpan ke database
            success = self.db.tambah_pembayaran(
                self.selected_kunjungan_id, jumlah_bayar, metode
            )
            
            if success:
                messagebox.showinfo("Berhasil", "Pembayaran berhasil diproses!")
                
                # Update form
                self.cari_kunjungan_untuk_bayar()
                self.jumlah_bayar_var.set("")
                
                # Refresh data
                self.load_kunjungan_belum_lunas()
                self.load_riwayat_pembayaran_harian()
                
                self.status_bar.config(text="Pembayaran berhasil diproses")
            else:
                messagebox.showerror("Error", "Gagal memproses pembayaran!")
    
    def cetak_struk(self):
        """Cetak struk pembayaran"""
        if not hasattr(self, 'selected_kunjungan_id'):
            messagebox.showwarning("Peringatan", "Pilih kunjungan terlebih dahulu!")
            return
        
        # Ambil riwayat pembayaran terakhir
        riwayat = self.db.get_pembayaran_by_kunjungan(self.selected_kunjungan_id)
        if not riwayat:
            messagebox.showwarning("Peringatan", "Belum ada pembayaran untuk kunjungan ini!")
            return
        
        # Ambil pembayaran terakhir
        pembayaran_terakhir = riwayat[-1]
        
        # Tampilkan struk dalam messagebox
        struk_text = f"""
        =================================
                  STRUK PEMBAYARAN
        =================================
        No. Transaksi : {pembayaran_terakhir['id_pembayaran']}
        Tanggal       : {pembayaran_terakhir['tanggal_bayar']}
        
        Data Pasien:
        ----------
        Nama         : {self.selected_kunjungan.get('nama_pasien', '-')}
        Alamat       : {self.selected_kunjungan.get('alamat', '-')}
        Telepon      : {self.selected_kunjungan.get('no_telepon', '-')}
        
        Data Kunjungan:
        -------------
        Dokter       : {self.selected_kunjungan.get('nama_dokter', '-')}
        Diagnosa     : {self.selected_kunjungan.get('diagnosa', '-')[:50]}
        
        Pembayaran:
        ----------
        Jumlah Bayar : Rp {pembayaran_terakhir['jumlah_bayar']:,}
        Metode       : {pembayaran_terakhir['metode_pembayaran']}
        
        =================================
             TERIMA KASIH
        =================================
        """
        
        messagebox.showinfo("Struk Pembayaran", struk_text)
        self.status_bar.config(text="Struk berhasil dicetak")
    
    def load_riwayat_pembayaran_harian(self):
        """Load riwayat pembayaran hari ini"""
        for item in self.riwayat_pembayaran_tree.get_children():
            self.riwayat_pembayaran_tree.delete(item)
        
        # Ambil tanggal hari ini
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        riwayat_data = self.db.get_total_pembayaran_harian(today)
        
        if riwayat_data:
            for riwayat in riwayat_data:
                self.riwayat_pembayaran_tree.insert('', 'end', values=(
                    riwayat.get('jumlah_transaksi', '-'),
                    riwayat.get('tanggal', '-'),
                    "-",
                    f"Rp {riwayat.get('total_pembayaran', 0):,}",
                    "-",
                    today
                ))
        
        # Ambil detail transaksi terbaru
        query = """
            SELECT p.*, k.id_kunjungan, ps.nama as nama_pasien
            FROM pembayaran p
            JOIN kunjungan k ON p.id_kunjungan = k.id_kunjungan
            JOIN pasien ps ON k.id_pasien = ps.id_pasien
            WHERE DATE(p.tanggal_bayar) = %s
            ORDER BY p.tanggal_bayar DESC
            LIMIT 10
        """
        params = (today,)
        detail_data = self.db.execute_query(query, params, fetch=True)
        
        if detail_data:
            for i, transaksi in enumerate(detail_data):
                self.riwayat_pembayaran_tree.insert('', 'end', values=(
                    transaksi['id_pembayaran'],
                    transaksi['id_kunjungan'],
                    transaksi['nama_pasien'],
                    f"Rp {transaksi['jumlah_bayar']:,}",
                    transaksi['metode_pembayaran'],
                    transaksi['tanggal_bayar'].strftime("%H:%M:%S")
                ))
    
    # ========== METHOD BANTUAN ==========
    def daftarkan_pasien_dengan_pemeriksaan(self):
        """Mendaftarkan pasien baru DENGAN pemeriksaan awal"""
    # 1. Validasi data pribadi
        nama = self.nama_entry.get().strip()
        umur = self.umur_entry.get().strip()
        alamat = self.alamat_text.get("1.0", tk.END).strip()
        telepon = self.telp_entry.get().strip()
    
        if not nama or not umur:
            messagebox.showwarning("Peringatan", "Nama dan umur harus diisi!")
            return
    
        try:
            umur = int(umur)
        except:
            messagebox.showwarning("Peringatan", "Umur harus berupa angka!")
            return
    
    # 2. Daftarkan pasien ke database
        pasien = self.sistem.daftar_pasien_baru(
            nama, umur, self.jk_var.get(), alamat, telepon
        )
    
        if not pasien:
            messagebox.showerror("Error", "Gagal mendaftarkan pasien!")
            return
    
    # 3. Lakukan pemeriksaan awal jika ada data
        try:
        # Ambil data pemeriksaan
            tensi_sys = self.tensi_sys.get().strip()
            tensi_dia = self.tensi_dia.get().strip()
            berat = self.berat_badan.get().strip()
            tinggi = self.tinggi_badan.get().strip()
            suhu = self.suhu_badan.get().strip()
            detak = self.detak_jantung.get().strip()
            goldar = self.golongan_darah.get().strip()
            catatan = self.catatan_pemeriksaan.get("1.0", tk.END).strip()
        
        # Jika ada data pemeriksaan, simpan
            if tensi_sys and tensi_dia and berat and tinggi:
                # Inisialisasi pemeriksa
                from pemeriksaan import PemeriksaanMedis
                pemeriksa = PemeriksaanMedis(self.db)
            
            # Lakukan pemeriksaan
                hasil = pemeriksa.lakukan_pemeriksaan_awal(
                    pasien=pasien,
                    tensi_sistolik=int(tensi_sys),
                    tensi_diastolik=int(tensi_dia),
                    berat_badan=float(berat),
                    tinggi_badan=float(tinggi),
                    suhu_badan=float(suhu) if suhu else 36.5,
                    detak_jantung=int(detak) if detak else 72,
                    golongan_darah=goldar,
                    catatan=catatan
                )
            
                messagebox.showinfo(
                    "Berhasil",
                    f"Pasien berhasil didaftarkan!\n\n"
                    f"ID Pasien: {pasien.id_person}\n"
                    f"Nama: {pasien.nama}\n\n"
                    f"Hasil Pemeriksaan Awal:\n"
                    f"• Tensi: {hasil.tensi} mmHg ({hasil.status_tensi})\n"
                    f"• BMI: {hasil.bmi:.1f} ({hasil.kategori_bmi})\n"
                    f"• Golongan Darah: {goldar if goldar else 'Belum diisi'}"
                )
            else:
            # Hanya daftar tanpa pemeriksaan
                messagebox.showinfo(
                    "Berhasil",
                    f"Pasien berhasil didaftarkan!\n"
                    f"ID Pasien: {pasien.id_person}\n"
                    f"Nama: {pasien.nama}"
                )
        
        # 4. Reset form
            self.reset_form_pendaftaran()
            self.load_data_pasien()
            self.load_pasien_management_data()
        
        # 5. Kembali ke tab data pribadi
            self.notebook.select(0)
        
            self.status_bar.config(text=f"Pasien baru: {pasien.nama}")
        
        except ValueError as e:
            messagebox.showwarning("Peringatan", f"Data pemeriksaan tidak valid: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")

    def reset_form_pendaftaran(self):
        """Reset semua form pendaftaran dan pemeriksaan"""
    # Reset data pribadi
        self.nama_entry.delete(0, tk.END)
        self.umur_entry.delete(0, tk.END)
        self.alamat_text.delete("1.0", tk.END)
        self.telp_entry.delete(0, tk.END)
        self.jk_var.set("Laki-laki")
    
    # Reset pemeriksaan
        self.tensi_sys.delete(0, tk.END)
        self.tensi_dia.delete(0, tk.END)
        self.berat_badan.delete(0, tk.END)
        self.tinggi_badan.delete(0, tk.END)
        self.suhu_badan.delete(0, tk.END)
        self.detak_jantung.delete(0, tk.END)
        self.golongan_darah.set("")
        self.catatan_pemeriksaan.delete("1.0", tk.END)
    
    def reset_form(self):
        """Reset form pendaftaran"""
        self.nama_entry.delete(0, tk.END)
        self.umur_entry.delete(0, tk.END)
        self.alamat_text.delete("1.0", tk.END)
        self.telp_entry.delete(0, tk.END)
        self.jk_var.set("Laki-laki")
    
    def load_data_pasien(self):
        """Memuat data pasien ke treeview"""
        # Clear existing data
        for item in self.pasien_tree.get_children():
            self.pasien_tree.delete(item)
        
        # Load from database
        pasien_data = self.db.get_semua_pasien()
        if pasien_data:
            for pasien in pasien_data:
                self.pasien_tree.insert('', 'end', values=(
                    pasien['id_pasien'],
                    pasien['nama'],
                    pasien['umur'],
                    pasien['jenis_kelamin'],
                    pasien['no_telepon'],
                    pasien['tanggal_daftar']
                ))
    
    def load_data_dokter(self):
        """Memuat data dokter ke treeview"""
        for item in self.dokter_tree.get_children():
            self.dokter_tree.delete(item)
        
        dokter_data = self.db.get_semua_dokter()
        if dokter_data:
            for dokter in dokter_data:
                self.dokter_tree.insert('', 'end', values=(
                    dokter['id_dokter'],
                    dokter['nama'],
                    dokter['spesialisasi'],
                    dokter['no_telepon']
                ))
    
    def load_statistik(self):
        """Memuat data statistik"""
        for item in self.stats_tree.get_children():
            self.stats_tree.delete(item)
        
        stats_data = self.db.get_statistik_harian()
        if stats_data:
            for stat in stats_data:
                self.stats_tree.insert('', 'end', values=(
                    stat['tanggal'],
                    stat['jumlah_pasien'],
                    f"Rp {stat['total_pendapatan']:,}"
                ))
    
    def load_statistik_pembayaran(self):
        """Memuat statistik pembayaran"""
        for item in self.pembayaran_stats_tree.get_children():
            self.pembayaran_stats_tree.delete(item)
        
        # Ambil data bulan ini
        start_date = datetime.datetime.now().replace(day=1).strftime("%Y-%m-%d")
        end_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        stats_data = self.db.get_statistik_pembayaran(start_date, end_date)
        if stats_data:
            for stat in stats_data:
                self.pembayaran_stats_tree.insert('', 'end', values=(
                    stat['tanggal'],
                    stat['jumlah_kunjungan'],
                    stat['jumlah_transaksi'],
                    f"Rp {stat['total_pembayaran']:,}"
                ))
    
    def refresh_laporan(self):
        """Refresh semua data laporan"""
        self.load_statistik()
        self.load_statistik_pembayaran()
        self.status_bar.config(text="Data laporan direfresh")
    
    def run(self):
        """Menjalankan aplikasi"""
        self.root.mainloop()

def main():
    """Fungsi utama untuk menjalankan GUI"""
    root = tk.Tk()
    app = HospitalGUI(root)
    app.run()

if __name__ == "__main__":
    main()