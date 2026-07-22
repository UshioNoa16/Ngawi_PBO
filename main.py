import tkinter as tk
from tkinter import messagebox, simpledialog
from model import LibraryModel
from view import MainView, BookManagementView, LoanManagementView

class AppController:
    """Controller yang menghubungkan Model dan View"""
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("E-Library Digital System - Kelompok PBO")

        # Menempatkan Jendela Aplikasi Tepat di Tengah Layar
        window_width = 820
        window_height = 530

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        center_x = int((screen_width / 2) - (window_width / 2))
        center_y = int((screen_height / 2) - (window_height / 2))

        self.root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

        self.model = LibraryModel()
        self.view = MainView(self.root)

        self.__setup_menu()
        self.__bind_events()

        self.load_books()
        self.load_loans()

    def __setup_menu(self):
        """Menyiapkan Navigasi Menu Bar Ringkas"""
        menubar = tk.Menu(self.root)

        # Hanya Menu Navigasi
        nav_menu = tk.Menu(menubar, tearoff=0)
        nav_menu.add_command(label="Katalog Buku", command=lambda: self.view.show_frame(BookManagementView))
        nav_menu.add_command(label="Sirkulasi Peminjaman", command=lambda: self.view.show_frame(LoanManagementView))
        menubar.add_cascade(label="Navigasi", menu=nav_menu)

        self.root.config(menu=menubar)

    def __bind_events(self):
        # Event Handlers Buku
        bv = self.view.frames[BookManagementView]
        bv.btn_add.config(command=self.add_book_handler)
        bv.btn_update.config(command=self.update_book_handler)
        bv.btn_delete.config(command=self.delete_book_handler)
        bv.tree.bind("<<TreeviewSelect>>", self.on_book_select)

        # Event Handlers Peminjaman
        lv = self.view.frames[LoanManagementView]
        lv.btn_save_loan.config(command=self.add_loan_handler)
        lv.btn_return.config(command=self.return_book_handler)
        lv.btn_delete_loan.config(command=self.delete_loan_handler)

    # ==================== HANDLER BUKU ====================
    def load_books(self):
        bv = self.view.frames[BookManagementView]
        bv.tree.delete(*bv.tree.get_children())
        for row in self.model.get_all_books():
            bv.tree.insert("", tk.END, values=row)

    def add_book_handler(self):
        bv = self.view.frames[BookManagementView]
        try:
            title = bv.ent_title.get().strip()
            author = bv.ent_author.get().strip()
            category = bv.combo_category.get().strip()
            stock = int(bv.ent_stock.get().strip())

            if not title or not author or not category:
                messagebox.showwarning("Peringatan", "Semua kolom form harus diisi!")
                return

            self.model.add_book(title, author, category, stock)
            messagebox.showinfo("Sukses", "Buku berhasil ditambahkan!")
            bv.clear_form()
            self.load_books()
        except ValueError:
            messagebox.showerror("Error", "Stok harus berupa angka bulat!")

    def on_book_select(self, event):
        bv = self.view.frames[BookManagementView]
        selected = bv.tree.selection()
        if selected:
            data = bv.tree.item(selected[0])["values"]
            bv.clear_form()
            bv.ent_id.config(state="normal")
            bv.ent_id.insert(0, data[0])
            bv.ent_id.config(state="readonly")
            bv.ent_title.insert(0, data[1])
            bv.ent_author.insert(0, data[2])
            bv.combo_category.set(data[3])
            bv.ent_stock.insert(0, data[4])

            # Mengisi otomatis judul buku ke form peminjaman
            lv = self.view.frames[LoanManagementView]
            lv.ent_book_title.delete(0, tk.END)
            lv.ent_book_title.insert(0, data[1])

    def update_book_handler(self):
        bv = self.view.frames[BookManagementView]
        try:
            book_id = bv.ent_id.get()
            if not book_id:
                messagebox.showwarning("Peringatan", "Pilih data buku dari tabel terlebih dahulu!")
                return

            title = bv.ent_title.get().strip()
            author = bv.ent_author.get().strip()
            category = bv.combo_category.get().strip()
            stock = int(bv.ent_stock.get().strip())

            self.model.update_book(book_id, title, author, category, stock)
            messagebox.showinfo("Sukses", "Data buku berhasil diperbarui!")
            bv.clear_form()
            self.load_books()
        except ValueError:
            messagebox.showerror("Error", "Stok harus berupa angka!")

    def delete_book_handler(self):
        bv = self.view.frames[BookManagementView]
        book_id = bv.ent_id.get()
        if not book_id:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return

        if messagebox.askyesno("Konfirmasi Hapus", "Apakah Anda yakin ingin menghapus buku ini?"):
            self.model.delete_book(book_id)
            messagebox.showinfo("Sukses", "Data buku berhasil dihapus!")
            bv.clear_form()
            self.load_books()

    # ==================== HANDLER PEMINJAMAN & PENGEMBALIAN ====================
    def load_loans(self):
        lv = self.view.frames[LoanManagementView]
        lv.tree.delete(*lv.tree.get_children())
        for row in self.model.get_all_loans():
            lv.tree.insert("", tk.END, values=row)

    def add_loan_handler(self):
        lv = self.view.frames[LoanManagementView]
        try:
            member = lv.ent_member.get().strip()
            book_title = lv.ent_book_title.get().strip()
            days = int(lv.ent_borrow_days.get().strip())

            if not member or not book_title:
                messagebox.showwarning("Peringatan", "Nama Anggota dan Judul Buku wajib diisi!")
                return

            # Cek Stok & Ketersediaan Buku
            books = self.model.get_all_books()
            selected_book = next((b for b in books if b[1].lower() == book_title.lower()), None)
            
            if not selected_book:
                messagebox.showerror("Error", f"Buku dengan judul '{book_title}' tidak ditemukan di katalog!")
                return
            if selected_book[4] <= 0:
                messagebox.showwarning("Stok Habis", "Stok buku ini sedang habis!")
                return

            self.model.add_loan(member, selected_book[1], days)
            messagebox.showinfo("Sukses", "Peminjaman dicatat! Stok buku otomatis berkurang.")
            self.load_loans()
            self.load_books()
        except ValueError:
            messagebox.showerror("Error", "Durasi pinjam harus berupa angka!")

    def return_book_handler(self):
        lv = self.view.frames[LoanManagementView]
        selected = lv.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih transaksi yang akan dikembalikan dari tabel!")
            return

        row_data = lv.tree.item(selected[0])["values"]
        loan_id = row_data[0]
        book_title = row_data[2]
        status = row_data[6]

        if status == 'Dikembalikan':
            messagebox.showinfo("Info", "Buku ini sudah dikembalikan sebelumnya!")
            return

        # Pop-up dialog menanyakan hari keterlambatan
        late_input = simpledialog.askinteger("Pengembalian Buku", "Masukkan jumlah hari keterlambatan (Isi 0 jika tepat waktu):", minvalue=0)
        
        if late_input is not None:
            fine_amount = late_input * 2000
            self.model.return_book(loan_id, book_title, late_input)
            
            msg = f"Buku '{book_title}' berhasil dikembalikan!"
            if fine_amount > 0:
                msg += f"\n\n⚠️ Terlambat: {late_input} Hari\n💵 Denda: Rp {fine_amount:,}"
            else:
                msg += "\n\n✅ Tepat waktu (Tidak ada denda)."
                
            messagebox.showinfo("Pengembalian Sukses", msg)
            self.load_loans()
            self.load_books()

    def delete_loan_handler(self):
        lv = self.view.frames[LoanManagementView]
        selected = lv.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih baris riwayat transaksi yang ingin dihapus!")
            return

        loan_id = lv.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Konfirmasi", "Hapus riwayat transaksi ini?"):
            self.model.delete_loan(loan_id)
            messagebox.showinfo("Sukses", "Riwayat berhasil dihapus!")
            self.load_loans()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AppController()
    app.run()