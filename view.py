import tkinter as tk
from tkinter import ttk, messagebox

class LibraryView(tk.Tk):
    def __init__(self, controller=None):
        super().__init__()
        self.controller = controller

        self.title("E-Library Digital System")
        self.geometry("1050x700")
        self.configure(bg="#fbf8f3")

        self.option_add("*Font", "SegoeUI 10")
        
        self.__setup_styles()
        self.__create_widgets()

    def __setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Background Utama (Warm Cream) & Card (Off-white Warm)
        self.style.configure("TFrame", background="#fbf8f3")
        self.style.configure("Card.TFrame", background="#ffffff", relief="flat")

        # Label Text
        self.style.configure("TLabel", background="#ffffff", foreground="#4a3e3d", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", background="#3d312a", foreground="#f8f5f0", font=("Segoe UI", 14, "bold"))
        self.style.configure("SubHeader.TLabel", background="#ffffff", foreground="#2c221e", font=("Segoe UI", 11, "bold"))

        # Tombol Warnai Warm Earth Tone
        self.style.configure("Primary.TButton", background="#8c6d58", foreground="#ffffff", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=6)
        self.style.map("Primary.TButton", background=[("active", "#6f5442")])

        self.style.configure("Warning.TButton", background="#d99b26", foreground="#ffffff", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=6)
        self.style.map("Warning.TButton", background=[("active", "#b57f1c")])

        self.style.configure("Danger.TButton", background="#c85a54", foreground="#ffffff", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=6)
        self.style.map("Danger.TButton", background=[("active", "#a74540")])

        self.style.configure("Secondary.TButton", background="#a89f91", foreground="#ffffff", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=6)
        self.style.map("Secondary.TButton", background=[("active", "#8c8375")])

        # Style Table/Treeview (Warm Header & Soft Cream Selection)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#eee7de", foreground="#3d312a")
        self.style.configure("Treeview", rowheight=28, font=("Segoe UI", 9), fieldbackground="#ffffff", background="#ffffff")
        self.style.map("Treeview", background=[("selected", "#8c6d58")], foreground=[("selected", "#ffffff")])

    def __create_widgets(self):
        # Header Navbar
        header_frame = tk.Frame(self, bg="#3d312a", height=60)
        header_frame.pack(fill="x", side="top")
        
        lbl_title = ttk.Label(header_frame, text=" E-LIBRARY DIGITAL SYSTEM", style="Header.TLabel")
        lbl_title.pack(side="left", padx=20, pady=15)

        # Tab Navigation
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=15)

        # Tab 1: Books
        self.tab_books = ttk.Frame(self.notebook, style="TFrame")
        self.notebook.add(self.tab_books, text=" Katalog Buku ")
        self.__build_books_tab()

        # Tab 2: Loans
        self.tab_loans = ttk.Frame(self.notebook, style="TFrame")
        self.notebook.add(self.tab_loans, text=" Sirkulasi & Peminjaman ")
        self.__build_loans_tab()

    # ==================== TAB BUKU ====================
    def __build_books_tab(self):
        top_container = ttk.Frame(self.tab_books, style="TFrame")
        top_container.pack(fill="x", pady=(10, 5))

        form_card = ttk.Frame(top_container, style="Card.TFrame", padding=15)
        form_card.pack(fill="x")

        ttk.Label(form_card, text="Form Input Data Buku", style="SubHeader.TLabel").grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))

        ttk.Label(form_card, text="ID Buku").grid(row=1, column=0, sticky="w", pady=5)
        self.ent_id = ttk.Entry(form_card, state="readonly", width=10)
        self.ent_id.grid(row=1, column=1, sticky="w", padx=(0, 20), pady=5)

        ttk.Label(form_card, text="Judul Buku").grid(row=1, column=2, sticky="w", pady=5)
        self.ent_title = ttk.Entry(form_card, width=35)
        self.ent_title.grid(row=1, column=3, sticky="w", pady=5)

        ttk.Label(form_card, text="Penulis").grid(row=2, column=0, sticky="w", pady=5)
        self.ent_author = ttk.Entry(form_card, width=25)
        self.ent_author.grid(row=2, column=1, sticky="w", padx=(0, 20), pady=5)

        ttk.Label(form_card, text="Kategori").grid(row=2, column=2, sticky="w", pady=5)
        self.cb_category = ttk.Combobox(form_card, values=["Informatika", "Sistem Informasi", "Sains", "Fiksi", "Lainnya"], width=33, state="readonly")
        self.cb_category.grid(row=2, column=3, sticky="w", pady=5)

        ttk.Label(form_card, text="Stok").grid(row=3, column=0, sticky="w", pady=5)
        self.ent_stock = ttk.Entry(form_card, width=10)
        self.ent_stock.grid(row=3, column=1, sticky="w", padx=(0, 20), pady=5)

        btn_frame = ttk.Frame(form_card, style="Card.TFrame")
        btn_frame.grid(row=4, column=0, columnspan=4, sticky="w", pady=(15, 0))

        ttk.Button(btn_frame, text="Tambah Data", style="Primary.TButton", command=self.__on_add_book).pack(side="left", padx=(0, 8))
        ttk.Button(btn_frame, text="Update Data", style="Warning.TButton", command=self.__on_update_book).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="Hapus Data", style="Danger.TButton", command=self.__on_delete_book).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="Clear Form", style="Secondary.TButton", command=self.clear_book_form).pack(side="left", padx=8)

        table_card = ttk.Frame(self.tab_books, style="Card.TFrame", padding=15)
        table_card.pack(fill="both", expand=True, pady=10)

        search_frame = ttk.Frame(table_card, style="Card.TFrame")
        search_frame.pack(fill="x", pady=(0, 10))

        ttk.Label(search_frame, text="Cari Buku:").pack(side="left", padx=(0, 8))
        self.ent_search = ttk.Entry(search_frame, width=30)
        self.ent_search.pack(side="left", padx=(0, 8))
        ttk.Button(search_frame, text="Cari", style="Primary.TButton", command=self.__on_search_book).pack(side="left", padx=(0, 5))
        ttk.Button(search_frame, text="Refresh", style="Secondary.TButton", command=self.__on_refresh_books).pack(side="left")

        columns = ("id", "title", "author", "category", "stock")
        self.tree_books = ttk.Treeview(table_card, columns=columns, show="headings", selectmode="browse")

        self.tree_books.heading("id", text="ID")
        self.tree_books.heading("title", text="Judul Buku")
        self.tree_books.heading("author", text="Penulis")
        self.tree_books.heading("category", text="Kategori")
        self.tree_books.heading("stock", text="Stok")

        self.tree_books.column("id", width=50, anchor="center")
        self.tree_books.column("title", width=250)
        self.tree_books.column("author", width=180)
        self.tree_books.column("category", width=130)
        self.tree_books.column("stock", width=70, anchor="center")

        scrollbar = ttk.Scrollbar(table_card, orient="vertical", command=self.tree_books.yview)
        self.tree_books.configure(yscrollcommand=scrollbar.set)

        self.tree_books.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree_books.bind("<<TreeviewSelect>>", self.__on_tree_books_select)

    # ==================== TAB PEMINJAMAN ====================
    def __build_loans_tab(self):
        top_container = ttk.Frame(self.tab_loans, style="TFrame")
        top_container.pack(fill="x", pady=(10, 5))

        form_card = ttk.Frame(top_container, style="Card.TFrame", padding=15)
        form_card.pack(fill="x")

        ttk.Label(form_card, text="Form Transaksi Peminjaman / Pengembalian", style="SubHeader.TLabel").grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))

        ttk.Label(form_card, text="ID Pinjam").grid(row=1, column=0, sticky="w", pady=5)
        self.ent_loan_id = ttk.Entry(form_card, state="readonly", width=10)
        self.ent_loan_id.grid(row=1, column=1, sticky="w", padx=(0, 20), pady=5)

        ttk.Label(form_card, text="Nama Peminjam").grid(row=1, column=2, sticky="w", pady=5)
        self.ent_member = ttk.Entry(form_card, width=30)
        self.ent_member.grid(row=1, column=3, sticky="w", pady=5)

        ttk.Label(form_card, text="Judul Buku").grid(row=2, column=0, sticky="w", pady=5)
        self.ent_loan_book = ttk.Entry(form_card, width=30)
        self.ent_loan_book.grid(row=2, column=1, sticky="w", padx=(0, 20), pady=5)

        ttk.Label(form_card, text="Lama Pinjam (Hari)").grid(row=2, column=2, sticky="w", pady=5)
        self.ent_days = ttk.Entry(form_card, width=15)
        self.ent_days.grid(row=2, column=3, sticky="w", pady=5)

        ttk.Label(form_card, text="Keterlambatan (Hari)").grid(row=3, column=0, sticky="w", pady=5)
        self.ent_late = ttk.Entry(form_card, width=10)
        self.ent_late.insert(0, "0")
        self.ent_late.grid(row=3, column=1, sticky="w", padx=(0, 20), pady=5)

        btn_frame = ttk.Frame(form_card, style="Card.TFrame")
        btn_frame.grid(row=4, column=0, columnspan=4, sticky="w", pady=(15, 0))

        ttk.Button(btn_frame, text="Pinjam Buku", style="Primary.TButton", command=self.__on_add_loan).pack(side="left", padx=(0, 8))
        ttk.Button(btn_frame, text="Kembalikan Buku", style="Warning.TButton", command=self.__on_return_loan).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="Hapus Transaksi", style="Danger.TButton", command=self.__on_delete_loan).pack(side="left", padx=8)
        ttk.Button(btn_frame, text="Clear Form", style="Secondary.TButton", command=self.clear_loan_form).pack(side="left", padx=8)

        table_card = ttk.Frame(self.tab_loans, style="Card.TFrame", padding=15)
        table_card.pack(fill="both", expand=True, pady=10)

        columns = ("id", "member", "book", "days", "late", "fine", "status")
        self.tree_loans = ttk.Treeview(table_card, columns=columns, show="headings", selectmode="browse")

        self.tree_loans.heading("id", text="ID")
        self.tree_loans.heading("member", text="Nama Peminjam")
        self.tree_loans.heading("book", text="Judul Buku")
        self.tree_loans.heading("days", text="Pinjam (Hari)")
        self.tree_loans.heading("late", text="Terlambat")
        self.tree_loans.heading("fine", text="Denda (Rp)")
        self.tree_loans.heading("status", text="Status")

        self.tree_loans.column("id", width=40, anchor="center")
        self.tree_loans.column("member", width=150)
        self.tree_loans.column("book", width=220)
        self.tree_loans.column("days", width=90, anchor="center")
        self.tree_loans.column("late", width=80, anchor="center")
        self.tree_loans.column("fine", width=100, anchor="e")
        self.tree_loans.column("status", width=100, anchor="center")

        scrollbar_l = ttk.Scrollbar(table_card, orient="vertical", command=self.tree_loans.yview)
        self.tree_loans.configure(yscrollcommand=scrollbar_l.set)

        self.tree_loans.pack(side="left", fill="both", expand=True)
        scrollbar_l.pack(side="right", fill="y")
        self.tree_loans.bind("<<TreeviewSelect>>", self.__on_tree_loans_select)

    # ==================== LOGIC HELPERS ====================
    def set_controller(self, controller):
        self.controller = controller

    def clear_book_form(self):
        self.ent_id.config(state="normal")
        self.ent_id.delete(0, tk.END)
        self.ent_id.config(state="readonly")
        self.ent_title.delete(0, tk.END)
        self.ent_author.delete(0, tk.END)
        self.cb_category.set("")
        self.ent_stock.delete(0, tk.END)

    def clear_loan_form(self):
        self.ent_loan_id.config(state="normal")
        self.ent_loan_id.delete(0, tk.END)
        self.ent_loan_id.config(state="readonly")
        self.ent_member.delete(0, tk.END)
        self.ent_loan_book.delete(0, tk.END)
        self.ent_days.delete(0, tk.END)
        self.ent_late.delete(0, tk.END)
        self.ent_late.insert(0, "0")

    def display_books(self, books):
        for item in self.tree_books.get_children():
            self.tree_books.delete(item)
        for book in books:
            self.tree_books.insert("", tk.END, values=book)

    def display_loans(self, loans):
        for item in self.tree_loans.get_children():
            self.tree_loans.delete(item)
        for loan in loans:
            self.tree_loans.insert("", tk.END, values=loan)

    def __on_tree_books_select(self, event):
        selected = self.tree_books.selection()
        if selected:
            values = self.tree_books.item(selected[0], "values")
            self.ent_id.config(state="normal")
            self.ent_id.delete(0, tk.END)
            self.ent_id.insert(0, values[0])
            self.ent_id.config(state="readonly")
            self.ent_title.delete(0, tk.END)
            self.ent_title.insert(0, values[1])
            self.ent_author.delete(0, tk.END)
            self.ent_author.insert(0, values[2])
            self.cb_category.set(values[3])
            self.ent_stock.delete(0, tk.END)
            self.ent_stock.insert(0, values[4])

    def __on_tree_loans_select(self, event):
        selected = self.tree_loans.selection()
        if selected:
            values = self.tree_loans.item(selected[0], "values")
            self.ent_loan_id.config(state="normal")
            self.ent_loan_id.delete(0, tk.END)
            self.ent_loan_id.insert(0, values[0])
            self.ent_loan_id.config(state="readonly")
            self.ent_member.delete(0, tk.END)
            self.ent_member.insert(0, values[1])
            self.ent_loan_book.delete(0, tk.END)
            self.ent_loan_book.insert(0, values[2])
            self.ent_days.delete(0, tk.END)
            self.ent_days.insert(0, values[3])

    def __on_add_book(self):
        if self.controller:
            self.controller.add_book(self.ent_title.get(), self.ent_author.get(), self.cb_category.get(), self.ent_stock.get())

    def __on_update_book(self):
        if self.controller:
            self.controller.update_book(self.ent_id.get(), self.ent_title.get(), self.ent_author.get(), self.cb_category.get(), self.ent_stock.get())

    def __on_delete_book(self):
        if self.controller:
            self.controller.delete_book(self.ent_id.get())

    def __on_search_book(self):
        if self.controller:
            self.controller.search_books(self.ent_search.get())

    def __on_refresh_books(self):
        self.ent_search.delete(0, tk.END)
        if self.controller:
            self.controller.load_books()

    def __on_add_loan(self):
        if self.controller:
            self.controller.add_loan(self.ent_member.get(), self.ent_loan_book.get(), self.ent_days.get())

    def __on_return_loan(self):
        if self.controller:
            self.controller.return_book(self.ent_loan_id.get(), self.ent_loan_book.get(), self.ent_late.get())

    def __on_delete_loan(self):
        if self.controller:
            self.controller.delete_loan(self.ent_loan_id.get())