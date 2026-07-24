import tkinter as tk
from tkinter import ttk

class MainView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill="both", expand=True)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        # ==================== WARNA SIDEBAR (HITAM & EMAS) ====================
        self.COLOR_SIDEBAR_BG = "#121212"      # Hitam Gelap
        self.COLOR_SIDEBAR_BTN = "#1E1E1E"     # Tombol Normal
        self.COLOR_GOLD_PRIMARY = "#D4AF37"   # Emas Utama
        self.COLOR_GOLD_LIGHT = "#F3E5AB"     # Teks Emas
        self.COLOR_GOLD_HOVER = "#B8962E"     # Emas Hover

        # Styling Area Terang (Form & Tabel)
        self.style.configure(".", font=("Segoe UI", 9))
        self.style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), foreground="#111111")
        self.style.configure("Primary.TButton", font=("Segoe UI", 9, "bold"))
        self.style.configure("Secondary.TButton", font=("Segoe UI", 9))
        self.style.configure("Danger.TButton", font=("Segoe UI", 9))

        # ==================== SIDEBAR ====================
        self.sidebar = tk.Frame(self, bg=self.COLOR_SIDEBAR_BG, width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand_label = tk.Label(
            self.sidebar, 
            text="📖 E-Library Digital", 
            font=("Segoe UI", 12, "bold"), 
            bg=self.COLOR_SIDEBAR_BG, 
            fg=self.COLOR_GOLD_PRIMARY
        )
        brand_label.pack(pady=(20, 25), padx=15, anchor="w")

        self.nav_buttons = {}
        pages = [
            ("BookManagementView", "📚  Katalog Buku"),
            ("MemberManagementView", "👤  Data Anggota"),
            ("BorrowView", "📥  Peminjaman Buku"),
            ("ReturnView", "↩️  Pengembalian Buku")
        ]

        for cls_name, label in pages:
            btn = tk.Button(
                self.sidebar, text=label, font=("Segoe UI", 9, "bold" if cls_name == "BookManagementView" else "normal"),
                bg=self.COLOR_GOLD_PRIMARY if cls_name == "BookManagementView" else self.COLOR_SIDEBAR_BTN,
                fg="#000000" if cls_name == "BookManagementView" else self.COLOR_GOLD_LIGHT,
                bd=0, relief="flat", activebackground=self.COLOR_GOLD_HOVER, activeforeground="#000000",
                anchor="w", padx=15, pady=10, cursor="hand2"
            )
            btn.pack(fill="x", pady=2)
            self.nav_buttons[cls_name] = btn

        # ==================== CONTAINER KONTEN TERANG ====================
        self.container = tk.Frame(self)
        self.container.pack(side="right", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for PageClass in (BookManagementView, MemberManagementView, BorrowView, ReturnView):
            frame = PageClass(parent=self.container)
            self.frames[PageClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.nav_buttons["BookManagementView"].config(command=lambda: self.switch_page(BookManagementView))
        self.nav_buttons["MemberManagementView"].config(command=lambda: self.switch_page(MemberManagementView))
        self.nav_buttons["BorrowView"].config(command=lambda: self.switch_page(BorrowView))
        self.nav_buttons["ReturnView"].config(command=lambda: self.switch_page(ReturnView))

        self.show_frame(BookManagementView)

    def switch_page(self, page_class):
        self.show_frame(page_class)
        for name, btn in self.nav_buttons.items():
            btn.config(bg=self.COLOR_SIDEBAR_BTN, fg=self.COLOR_GOLD_LIGHT, font=("Segoe UI", 9))
        self.nav_buttons[page_class.__name__].config(bg=self.COLOR_GOLD_PRIMARY, fg="#000000", font=("Segoe UI", 9, "bold"))

    def show_frame(self, page_class):
        frame = self.frames[page_class]
        frame.tkraise()


class BookManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Katalog Data Buku", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ttk.LabelFrame(self, text=" Form Input Data Buku ")
        form_frame.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form_frame)
        inner.pack(fill="x", padx=10, pady=10)

        ttk.Label(inner, text="Kode Buku:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_code = ttk.Entry(inner, width=15)
        self.ent_code.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Judul Buku:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_title = ttk.Entry(inner, width=28)
        self.ent_title.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Penulis:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_author = ttk.Entry(inner, width=20)
        self.ent_author.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(inner, text="Kategori:").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.combo_category = ttk.Combobox(inner, values=["Fiksi", "Sains", "Teknologi", "Sejarah", "Lainnya"], width=26)
        self.combo_category.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Stok:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_stock = ttk.Entry(inner, width=12)
        self.ent_stock.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=20, pady=8)

        self.btn_add = ttk.Button(btn_frame, text="✚ Tambah Data", style="Primary.TButton")
        self.btn_add.pack(side="left", padx=4)

        self.btn_update = ttk.Button(btn_frame, text="✏️ Update Data", style="Secondary.TButton")
        self.btn_update.pack(side="left", padx=4)

        self.btn_delete = ttk.Button(btn_frame, text="🗑️ Hapus Data", style="Danger.TButton")
        self.btn_delete.pack(side="left", padx=4)

        self.btn_clear = ttk.Button(btn_frame, text="Clear Form", style="Secondary.TButton", command=self.clear_form)
        self.btn_clear.pack(side="left", padx=4)

        search_frame = ttk.Frame(self)
        search_frame.pack(fill="x", padx=20, pady=(5, 0))
        ttk.Label(search_frame, text="🔍 Cari Buku:", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 5))
        self.ent_search = ttk.Entry(search_frame, width=30)
        self.ent_search.pack(side="left", padx=5)

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree = ttk.Treeview(table_frame, columns=("Kode", "Judul", "Penulis", "Kategori", "Stok"), show="headings")
        self.tree.heading("Kode", text="Kode Buku")
        self.tree.heading("Judul", text="Judul Buku")
        self.tree.heading("Penulis", text="Penulis")
        self.tree.heading("Kategori", text="Kategori")
        self.tree.heading("Stok", text="Stok")
        self.tree.column("Kode", width=80, anchor="center")
        self.tree.column("Stok", width=60, anchor="center")
        self.tree.pack(fill="both", expand=True)

    def clear_form(self):
        self.ent_code.config(state="normal")
        self.ent_code.delete(0, tk.END)
        self.ent_title.delete(0, tk.END)
        self.ent_author.delete(0, tk.END)
        self.combo_category.set('')
        self.ent_stock.delete(0, tk.END)


class MemberManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Manajemen Data Anggota", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ttk.LabelFrame(self, text=" Form Input Anggota ")
        form_frame.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form_frame)
        inner.pack(fill="x", padx=10, pady=10)

        ttk.Label(inner, text="ID Anggota:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_id = ttk.Entry(inner, width=15)
        self.ent_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Nama Lengkap:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_name = ttk.Entry(inner, width=28)
        self.ent_name.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Email (Unik):").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_email = ttk.Entry(inner, width=22)
        self.ent_email.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(inner, text="No. HP (Unik):").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.ent_phone = ttk.Entry(inner, width=28)
        self.ent_phone.grid(row=1, column=3, padx=5, pady=5)

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=20, pady=8)

        self.btn_add = ttk.Button(btn_frame, text="✚ Tambah Anggota", style="Primary.TButton")
        self.btn_add.pack(side="left", padx=4)

        self.btn_update = ttk.Button(btn_frame, text="✏️ Update Data", style="Secondary.TButton")
        self.btn_update.pack(side="left", padx=4)

        self.btn_delete = ttk.Button(btn_frame, text="🗑️ Hapus Anggota", style="Danger.TButton")
        self.btn_delete.pack(side="left", padx=4)

        self.btn_clear = ttk.Button(btn_frame, text="Clear Form", style="Secondary.TButton", command=self.clear_form)
        self.btn_clear.pack(side="left", padx=4)

        search_frame = ttk.Frame(self)
        search_frame.pack(fill="x", padx=20, pady=(5, 0))
        ttk.Label(search_frame, text="🔍 Cari Anggota:", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 5))
        self.ent_search = ttk.Entry(search_frame, width=30)
        self.ent_search.pack(side="left", padx=5)

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Nama", "Email", "Telepon"), show="headings")
        self.tree.heading("ID", text="ID Anggota")
        self.tree.heading("Nama", text="Nama Lengkap")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Telepon", text="No. Telepon/HP")
        self.tree.column("ID", width=80, anchor="center")
        self.tree.pack(fill="both", expand=True)

    def clear_form(self):
        self.ent_id.config(state="normal")
        self.ent_id.delete(0, tk.END)
        self.ent_name.delete(0, tk.END)
        self.ent_email.delete(0, tk.END)
        self.ent_phone.delete(0, tk.END)


class BorrowView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Sirkulasi Peminjaman Buku", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form = ttk.LabelFrame(self, text=" Form Peminjaman Buku ")
        form.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form)
        inner.pack(fill="x", padx=10, pady=10)

        # 1. PILIH / KETIK ANGGOTA LANGSUNG
        ttk.Label(inner, text="Pilih Anggota:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.combo_member = ttk.Combobox(inner, width=32)
        self.combo_member.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Durasi (Hari):").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_borrow_days = ttk.Entry(inner, width=8)
        self.ent_borrow_days.insert(0, "7")
        self.ent_borrow_days.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        # 2. PILIH / KETIK BUKU LANGSUNG
        ttk.Label(inner, text="Pilih Buku:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.combo_book = ttk.Combobox(inner, width=32)
        self.combo_book.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        self.btn_add_draft = ttk.Button(inner, text="➕ Tambah Draf", style="Secondary.TButton")
        self.btn_add_draft.grid(row=1, column=2, padx=5, pady=5, sticky="w")

        # 3. DRAF BUKU DIPILIH
        ttk.Label(inner, text="Draf Buku Dipilih:\n(Maks 4 Buku)", justify="right").grid(row=2, column=0, padx=5, pady=5, sticky="ne")
        
        draft_box = ttk.Frame(inner)
        draft_box.grid(row=2, column=1, columnspan=2, padx=5, pady=5, sticky="we")

        self.list_draft = tk.Listbox(draft_box, height=3, font=("Segoe UI", 9), bd=1, relief="solid")
        self.list_draft.pack(side="left", fill="both", expand=True)

        self.btn_remove_draft = ttk.Button(inner, text="❌ Hapus Draf", style="Danger.TButton")
        self.btn_remove_draft.grid(row=2, column=3, padx=5, pady=5, sticky="nw")

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=20, pady=8)

        self.btn_save_loan = ttk.Button(btn_frame, text="📥 Simpan Peminjaman", style="Primary.TButton")
        self.btn_save_loan.pack(side="left", padx=4)

        # TABEL DAFTAR PEMINJAMAN
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        ttk.Label(table_frame, text="Daftar Peminjaman Aktif:", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 5))

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Anggota", "Buku", "Tgl Pinjam", "Tenggat", "Status"), show="headings")
        cols = [("ID", 40), ("Anggota", 140), ("Buku", 250), ("Tgl Pinjam", 90), ("Tenggat", 90), ("Status", 80)]
        for col, width in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center" if col in ("ID", "Tgl Pinjam", "Tenggat", "Status") else "w")
        self.tree.pack(fill="both", expand=True)


class ReturnView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Sirkulasi Pengembalian Buku", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form = ttk.LabelFrame(self, text=" Form Pengembalian Buku ")
        form.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form)
        inner.pack(fill="x", padx=10, pady=10)

        ttk.Label(inner, text="Pilih Anggota:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.combo_member = ttk.Combobox(inner, width=30)
        self.combo_member.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Buku Dipinjam:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.combo_book = ttk.Combobox(inner, width=35)
        self.combo_book.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=20, pady=8)

        self.btn_return = ttk.Button(btn_frame, text="↩️ Proses Pengembalian Buku", style="Primary.TButton")
        self.btn_return.pack(side="left", padx=4)

        history_frame = ttk.LabelFrame(self, text=" Riwayat Pengembalian Selesai ")
        history_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree_history = ttk.Treeview(history_frame, columns=("ID", "Anggota", "Buku", "Tgl Pinjam", "Tenggat", "Tgl Kembali", "Terlambat", "Denda"), show="headings")
        cols_hist = [("ID", 40), ("Anggota", 130), ("Buku", 150), ("Tgl Pinjam", 85), ("Tenggat", 85), ("Tgl Kembali", 85), ("Terlambat", 65), ("Denda", 80)]
        for col, width in cols_hist:
            self.tree_history.heading(col, text=col)
            self.tree_history.column(col, width=width, anchor="center" if col not in ("Anggota", "Buku") else "w")
        self.tree_history.pack(fill="both", expand=True, padx=10, pady=5)