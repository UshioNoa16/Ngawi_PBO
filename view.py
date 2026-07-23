import tkinter as tk
from tkinter import ttk

class MainView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill="both", expand=True)

        # ------------------- TEMA SLATE & SOFT NEUTRAL -------------------
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Palette Warna Charcoal & Warm Accent
        self.COLOR_SIDEBAR = "#1C1917"        # Dark Warm Charcoal
        self.COLOR_SIDEBAR_BTN = "#292524"    # Tombol Sidebar Normal
        self.COLOR_SIDEBAR_HOVER = "#44403C"  # Hover Sidebar
        self.COLOR_SIDEBAR_TEXT = "#E7E5E4"   # Light Warm Gray Text
        
        self.COLOR_PRIMARY = "#D97706"        # Warm Amber / Oak Accent
        self.COLOR_PRIMARY_HOVER = "#B45309"  
        
        self.COLOR_BG = "#F5F5F4"             # Stone Warm Light Gray Background
        self.COLOR_CARD = "#FFFFFF"           
        self.COLOR_TEXT = "#1C1917"           
        self.COLOR_DANGER = "#DC2626"

        # Styles Configuration
        self.style.configure(".", background=self.COLOR_BG, foreground=self.COLOR_TEXT, font=("Segoe UI", 9))
        self.style.configure("TFrame", background=self.COLOR_BG)
        self.style.configure("Header.TLabel", font=("Segoe UI", 15, "bold"), foreground=self.COLOR_SIDEBAR, background=self.COLOR_BG)
        
        self.style.configure("TLabelframe", background=self.COLOR_CARD, borderwidth=1, relief="solid")
        self.style.configure("TLabelframe.Label", font=("Segoe UI", 9, "bold"), foreground=self.COLOR_PRIMARY, background=self.COLOR_CARD)
        self.style.configure("Card.TFrame", background=self.COLOR_CARD)
        self.style.configure("Card.TLabel", background=self.COLOR_CARD, font=("Segoe UI", 9))

        self.style.configure("Primary.TButton", font=("Segoe UI", 9, "bold"), background=self.COLOR_PRIMARY, foreground="white", borderwidth=0)
        self.style.map("Primary.TButton", background=[("active", self.COLOR_PRIMARY_HOVER)])

        self.style.configure("Danger.TButton", font=("Segoe UI", 9), background=self.COLOR_DANGER, foreground="white", borderwidth=0)
        self.style.map("Danger.TButton", background=[("active", "#DC2626")])

        self.style.configure("Secondary.TButton", font=("Segoe UI", 9), background="#E2E8F0", foreground=self.COLOR_TEXT, borderwidth=0)
        self.style.map("Secondary.TButton", background=[("active", "#CBD5E1")])

        self.style.configure("Treeview", background="white", foreground=self.COLOR_TEXT, rowheight=28, fieldbackground="white", font=("Segoe UI", 9))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#E2E8F0", foreground="#334155", borderwidth=1)
        self.style.map("Treeview", background=[("selected", "#DBEAFE")], foreground=[("selected", "#1E40AF")])

        # ------------------- SIDEBAR NAVIGATION -------------------
        self.sidebar = tk.Frame(self, bg=self.COLOR_SIDEBAR, width=210)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand_label = tk.Label(self.sidebar, text="📖 E-Library", font=("Segoe UI", 14, "bold"), bg=self.COLOR_SIDEBAR, fg="#F8FAFC")
        brand_label.pack(pady=(20, 25), padx=15, anchor="w")

        # Buttons Navigation
        self.btn_nav_books = tk.Button(
            self.sidebar, text="📚  Katalog Buku", font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_PRIMARY, fg="white", bd=0, relief="flat",
            activebackground=self.COLOR_SIDEBAR_HOVER, activeforeground="white",
            anchor="w", padx=15, pady=10, cursor="hand2",
            command=lambda: self.switch_and_highlight(BookManagementView, self.btn_nav_books)
        )
        self.btn_nav_books.pack(fill="x", pady=2)

        self.btn_nav_members = tk.Button(
            self.sidebar, text="👤  Data Anggota", font=("Segoe UI", 10),
            bg=self.COLOR_SIDEBAR_BTN, fg=self.COLOR_SIDEBAR_TEXT, bd=0, relief="flat",
            activebackground=self.COLOR_SIDEBAR_HOVER, activeforeground="white",
            anchor="w", padx=15, pady=10, cursor="hand2",
            command=lambda: self.switch_and_highlight(MemberManagementView, self.btn_nav_members)
        )
        self.btn_nav_members.pack(fill="x", pady=2)

        self.btn_nav_loans = tk.Button(
            self.sidebar, text="🔄  Sirkulasi Pinjam", font=("Segoe UI", 10),
            bg=self.COLOR_SIDEBAR_BTN, fg=self.COLOR_SIDEBAR_TEXT, bd=0, relief="flat",
            activebackground=self.COLOR_SIDEBAR_HOVER, activeforeground="white",
            anchor="w", padx=15, pady=10, cursor="hand2",
            command=lambda: self.switch_and_highlight(LoanManagementView, self.btn_nav_loans)
        )
        self.btn_nav_loans.pack(fill="x", pady=2)

        # Content Area
        self.container = tk.Frame(self, bg=self.COLOR_BG)
        self.container.pack(side="right", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for PageClass in (BookManagementView, MemberManagementView, LoanManagementView):
            frame = PageClass(parent=self.container)
            self.frames[PageClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(BookManagementView)

    def switch_and_highlight(self, page_class, active_btn):
        self.show_frame(page_class)
        for btn in (self.btn_nav_books, self.btn_nav_members, self.btn_nav_loans):
            btn.config(bg=self.COLOR_SIDEBAR_BTN, fg=self.COLOR_SIDEBAR_TEXT, font=("Segoe UI", 10))
        active_btn.config(bg=self.COLOR_PRIMARY, fg="white", font=("Segoe UI", 10, "bold"))

    def show_frame(self, page_class):
        frame = self.frames[page_class]
        frame.tkraise()


class BookManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#F1F5F9")
        ttk.Label(self, text="Katalog Data Buku", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ttk.LabelFrame(self, text=" Form Input Data Buku ")
        form_frame.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form_frame, style="Card.TFrame")
        inner.pack(fill="x", padx=10, pady=10)

        ttk.Label(inner, text="ID Buku:", style="Card.TLabel").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_id = ttk.Entry(inner, state="readonly", width=10)
        self.ent_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Judul Buku:", style="Card.TLabel").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_title = ttk.Entry(inner, width=28)
        self.ent_title.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Penulis:", style="Card.TLabel").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_author = ttk.Entry(inner, width=20)
        self.ent_author.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(inner, text="Kategori:", style="Card.TLabel").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.combo_category = ttk.Combobox(inner, values=["Fiksi", "Sains", "Teknologi", "Sejarah", "Lainnya"], width=26)
        self.combo_category.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Stok:", style="Card.TLabel").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_stock = ttk.Entry(inner, width=10)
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

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Judul", "Penulis", "Kategori", "Stok"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Judul", text="Judul Buku")
        self.tree.heading("Penulis", text="Penulis")
        self.tree.heading("Kategori", text="Kategori")
        self.tree.heading("Stok", text="Stok")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Stok", width=60, anchor="center")
        self.tree.pack(fill="both", expand=True)

    def clear_form(self):
        self.ent_id.config(state="normal")
        self.ent_id.delete(0, tk.END)
        self.ent_id.config(state="readonly")
        self.ent_title.delete(0, tk.END)
        self.ent_author.delete(0, tk.END)
        self.combo_category.set('')
        self.ent_stock.delete(0, tk.END)


class MemberManagementView(tk.Frame):
    """View Baru untuk Pengelolaan Data Anggota"""
    def __init__(self, parent):
        super().__init__(parent, bg="#F1F5F9")
        ttk.Label(self, text="Manajemen Data Anggota Perpustakaan", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ttk.LabelFrame(self, text=" Form Input Anggota ")
        form_frame.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form_frame, style="Card.TFrame")
        inner.pack(fill="x", padx=10, pady=10)

        ttk.Label(inner, text="ID Anggota:", style="Card.TLabel").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_id = ttk.Entry(inner, state="readonly", width=10)
        self.ent_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(inner, text="Nama Lengkap:", style="Card.TLabel").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_name = ttk.Entry(inner, width=28)
        self.ent_name.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Email:", style="Card.TLabel").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_email = ttk.Entry(inner, width=20)
        self.ent_email.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(inner, text="No. Telepon/WA:", style="Card.TLabel").grid(row=1, column=2, padx=5, pady=5, sticky="e")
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

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Nama", "Email", "Telepon"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nama", text="Nama Lengkap")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Telepon", text="No. Telepon")
        self.tree.column("ID", width=50, anchor="center")
        self.tree.pack(fill="both", expand=True)

    def clear_form(self):
        self.ent_id.config(state="normal")
        self.ent_id.delete(0, tk.END)
        self.ent_id.config(state="readonly")
        self.ent_name.delete(0, tk.END)
        self.ent_email.delete(0, tk.END)
        self.ent_phone.delete(0, tk.END)


class LoanManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#F1F5F9")
        ttk.Label(self, text="Sirkulasi Peminjaman & Pengembalian", style="Header.TLabel").pack(anchor="w", padx=20, pady=(15, 10))

        form = ttk.LabelFrame(self, text=" Form Transaksi Peminjaman Baru ")
        form.pack(fill="x", padx=20, pady=5)

        inner = ttk.Frame(form, style="Card.TFrame")
        inner.pack(fill="x", padx=10, pady=10)

        # Anggota Menggunakan Combobox (Dropdown)
        ttk.Label(inner, text="Pilih Anggota:", style="Card.TLabel").grid(row=0, column=0, padx=5, pady=5)
        self.combo_member = ttk.Combobox(inner, width=20, state="readonly")
        self.combo_member.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(inner, text="Judul Buku:", style="Card.TLabel").grid(row=0, column=2, padx=5, pady=5)
        self.ent_book_title = ttk.Entry(inner, width=22)
        self.ent_book_title.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(inner, text="Durasi (Hari):", style="Card.TLabel").grid(row=0, column=4, padx=5, pady=5)
        self.ent_borrow_days = ttk.Entry(inner, width=8)
        self.ent_borrow_days.grid(row=0, column=5, padx=5, pady=5)

        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=20, pady=8)

        self.btn_save_loan = ttk.Button(btn_frame, text="📥 Proses Pinjam", style="Primary.TButton")
        self.btn_save_loan.pack(side="left", padx=4)

        self.btn_return = ttk.Button(btn_frame, text="↩️ Kembalikan & Hitung Denda", style="Secondary.TButton")
        self.btn_return.pack(side="left", padx=4)

        self.btn_delete_loan = ttk.Button(btn_frame, text="🗑️ Hapus Riwayat", style="Danger.TButton")
        self.btn_delete_loan.pack(side="left", padx=4)

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Anggota", "Judul Buku", "Durasi", "Terlambat", "Denda", "Status"), show="headings")
        cols = [("ID", 40), ("Anggota", 120), ("Judul Buku", 160), ("Durasi", 60), ("Terlambat", 60), ("Denda", 80), ("Status", 90)]
        for col, width in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center" if col in ("ID", "Durasi", "Terlambat", "Status") else "w")
        self.tree.pack(fill="both", expand=True)