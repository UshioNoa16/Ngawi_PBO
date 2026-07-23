from tkinter import messagebox
from model import LibraryModel
from view import LibraryView

class LibraryController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)

        self.load_books()
        self.load_loans()

    def load_books(self, search_query=""):
        books = self.model.get_all_books(search_query)
        self.view.display_books(books)

    def load_loans(self):
        loans = self.model.get_all_loans()
        self.view.display_loans(loans)

    # --- BOOKS LOGIC ---
    def add_book(self, title, author, category, stock):
        if not title or not author or not category or not stock:
            messagebox.showwarning("Peringatan", "Semua kolom input buku harus diisi!")
            return
        try:
            stock_int = int(stock)
            self.model.add_book(title, author, category, stock_int)
            messagebox.showinfo("Sukses", "Buku berhasil ditambahkan!")
            self.view.clear_book_form()
            self.load_books()
        except ValueError:
            messagebox.showerror("Error", "Stok harus berupa angka integer!")

    def update_book(self, book_id, title, author, category, stock):
        if not book_id:
            messagebox.showwarning("Peringatan", "Pilih buku yang ingin diubah terlebih dahulu!")
            return
        try:
            stock_int = int(stock)
            self.model.update_book(int(book_id), title, author, category, stock_int)
            messagebox.showinfo("Sukses", "Data buku berhasil diperbarui!")
            self.view.clear_book_form()
            self.load_books()
        except ValueError:
            messagebox.showerror("Error", "Stok harus berupa angka integer!")

    def delete_book(self, book_id):
        if not book_id:
            messagebox.showwarning("Peringatan", "Pilih buku yang ingin dihapus terlebih dahulu!")
            return
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus buku ini?"):
            self.model.delete_book(int(book_id))
            messagebox.showinfo("Sukses", "Buku berhasil dihapus!")
            self.view.clear_book_form()
            self.load_books()

    def search_books(self, query):
        self.load_books(query)

    # --- LOANS LOGIC ---
    def add_loan(self, member, book_title, days):
        if not member or not book_title or not days:
            messagebox.showwarning("Peringatan", "Nama peminjam, judul buku, dan lama pinjam harus diisi!")
            return
        try:
            days_int = int(days)
            self.model.add_loan(member, book_title, days_int)
            messagebox.showinfo("Sukses", "Peminjaman berhasil dicatat!")
            self.view.clear_loan_form()
            self.load_loans()
            self.load_books()  # Refresh stok buku
        except ValueError:
            messagebox.showerror("Error", "Lama pinjam harus berupa angka!")

    def return_book(self, loan_id, book_title, late_days):
        if not loan_id:
            messagebox.showwarning("Peringatan", "Pilih transaksi yang ingin dikembalikan!")
            return
        try:
            late_int = int(late_days) if late_days else 0
            self.model.return_book(int(loan_id), book_title, late_int)
            messagebox.showinfo("Sukses", "Pengembalian buku berhasil dicatat!")
            self.view.clear_loan_form()
            self.load_loans()
            self.load_books()  # Refresh stok buku
        except ValueError:
            messagebox.showerror("Error", "Keterlambatan harus berupa angka!")

    def delete_loan(self, loan_id):
        if not loan_id:
            messagebox.showwarning("Peringatan", "Pilih transaksi yang ingin dihapus!")
            return
        if messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus transaksi ini?"):
            self.model.delete_loan(int(loan_id))
            messagebox.showinfo("Sukses", "Transaksi berhasil dihapus!")
            self.view.clear_loan_form()
            self.load_loans()

if __name__ == "__main__":
    app_model = LibraryModel()
    app_view = LibraryView()
    app_controller = LibraryController(app_model, app_view)
    app_view.mainloop()