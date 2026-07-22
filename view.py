import tkinter as tk
from tkinter import ttk

class MainView(tk.Frame):
    """Container Utama (Inheritance dari tk.Frame) untuk Frame Switching"""
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill="both", expand=True)

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        # Hanya mendaftarkan Halaman Buku dan Peminjaman
        for PageClass in (BookManagementView, LoanManagementView):
            frame = PageClass(parent=self.container)
            self.frames[PageClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Langsung tampilkan Katalog Buku saat aplikasi dibuka
        self.show_frame(BookManagementView)

    def show_frame(self, page_class):
        frame = self.frames[page_class]
        frame.tkraise()


class BookManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        
        ttk.Label(self, text="Katalog Buku", font=("Helvetica", 14, "bold")).pack(pady=8)

        # Form Input Buku
        form_frame = ttk.LabelFrame(self, text=" Form Data Buku ")
        form_frame.pack(fill="x", padx=15, pady=5)

        ttk.Label(form_frame, text="ID Buku:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.ent_id = ttk.Entry(form_frame, state="readonly", width=10)
        self.ent_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(form_frame, text="Judul Buku:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.ent_title = ttk.Entry(form_frame, width=25)
        self.ent_title.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Penulis:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.ent_author = ttk.Entry(form_frame, width=20)
        self.ent_author.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Kategori:").grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.combo_category = ttk.Combobox(form_frame, values=["Fiksi", "Sains", "Teknologi", "Sejarah", "Lainnya"], width=23)
        self.combo_category.grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Stok:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.ent_stock = ttk.Entry(form_frame, width=10)
        self.ent_stock.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # Action Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=15, pady=5)

        self.btn_add = ttk.Button(btn_frame, text="Tambah Data")
        self.btn_add.pack(side="left", padx=5)

        self.btn_update = ttk.Button(btn_frame, text="Update Data")
        self.btn_update.pack(side="left", padx=5)

        self.btn_delete = ttk.Button(btn_frame, text="Hapus Data")
        self.btn_delete.pack(side="left", padx=5)

        self.btn_clear = ttk.Button(btn_frame, text="Clear Form", command=self.clear_form)
        self.btn_clear.pack(side="left", padx=5)

        # Tabel Katalog Buku
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=15, pady=8)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Judul", "Penulis", "Kategori", "Stok"), show="headings", height=8)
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


class LoanManagementView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        
        ttk.Label(self, text="Peminjaman, Denda, Pengembalian", font=("Helvetica", 14, "bold")).pack(pady=8)

        # Form Input Peminjaman Baru
        form = ttk.LabelFrame(self, text=" Form Transaksi Peminjaman Baru ")
        form.pack(fill="x", padx=15, pady=5)

        ttk.Label(form, text="Anggota:").grid(row=0, column=0, padx=5, pady=5)
        self.ent_member = ttk.Entry(form, width=20)
        self.ent_member.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Judul Buku:").grid(row=0, column=2, padx=5, pady=5)
        self.ent_book_title = ttk.Entry(form, width=25)
        self.ent_book_title.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form, text="Durasi Pinjam (Hari):").grid(row=0, column=4, padx=5, pady=5)
        self.ent_borrow_days = ttk.Entry(form, width=12)
        self.ent_borrow_days.grid(row=0, column=5, padx=5, pady=5)

        # Action Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=15, pady=5)

        self.btn_save_loan = ttk.Button(btn_frame, text="Proses Pinjam")
        self.btn_save_loan.pack(side="left", padx=5)

        self.btn_return = ttk.Button(btn_frame, text="Kembalikan Buku & Hitung Denda")
        self.btn_return.pack(side="left", padx=5)

        self.btn_delete_loan = ttk.Button(btn_frame, text="Hapus Riwayat")
        self.btn_delete_loan.pack(side="left", padx=5)

        # Tabel Transaksi Peminjaman
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=15, pady=8)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Anggota", "Judul Buku", "Durasi", "Terlambat", "Denda", "Status"), show="headings", height=8)
        cols = [("ID", 40), ("Anggota", 130), ("Judul Buku", 180), ("Durasi", 70), ("Terlambat", 70), ("Denda", 85), ("Status", 95)]
        for col, width in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, anchor="center" if col in ("ID", "Durasi", "Terlambat", "Status") else "w")
        self.tree.pack(fill="both", expand=True)