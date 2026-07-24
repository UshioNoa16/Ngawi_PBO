import tkinter as tk
from tkinter import messagebox
from model import LibraryModel
from view import MainView, BookManagementView, MemberManagementView, BorrowView, ReturnView

class LibraryController:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Informasi Perpustakaan Digital")
        self.root.geometry("1000x650")
        self.root.minsize(900, 550)

        self.model = LibraryModel()
        self.view = MainView(self.root)

        # Mapping dictionary untuk konversi Nama/Judul ke ID/Kode
        self.member_name_to_id = {}
        self.book_title_to_code = {}
        
        # Mapping khusus pengembalian
        self.active_borrower_name_to_id = {}

        self.draft_books = [] # Simpan list (kode, judul)

        self._bind_events()
        self.refresh_all()

    def _bind_events(self):
        # 1. EVENT BUKU
        book_v = self.view.frames[BookManagementView]
        book_v.btn_add.config(command=self.add_book)
        book_v.btn_update.config(command=self.update_book)
        book_v.btn_delete.config(command=self.delete_book)
        book_v.ent_search.bind("<KeyRelease>", self.search_books)
        book_v.tree.bind("<<TreeviewSelect>>", self.on_book_select)

        # 2. EVENT ANGGOTA
        member_v = self.view.frames[MemberManagementView]
        member_v.btn_add.config(command=self.add_member)
        member_v.btn_update.config(command=self.update_member)
        member_v.btn_delete.config(command=self.delete_member)
        member_v.ent_search.bind("<KeyRelease>", self.search_members)
        member_v.tree.bind("<<TreeviewSelect>>", self.on_member_select)

        # 3. EVENT PEMINJAMAN & LIVE SEARCH
        borrow_v = self.view.frames[BorrowView]
        borrow_v.combo_member.bind("<KeyRelease>", self.on_typed_member_borrow)
        borrow_v.combo_book.bind("<KeyRelease>", self.on_typed_book_borrow)
        borrow_v.btn_add_draft.config(command=self.add_draft)
        borrow_v.btn_remove_draft.config(command=self.remove_draft)
        borrow_v.btn_save_loan.config(command=self.save_loan)

        # 4. EVENT PENGEMBALIAN
        return_v = self.view.frames[ReturnView]
        return_v.combo_member.bind("<KeyRelease>", self.on_typed_member_return)
        return_v.combo_member.bind("<<ComboboxSelected>>", self.on_return_member_selected)
        return_v.btn_return.config(command=self.process_return)

    def refresh_all(self):
        self.refresh_books()
        self.refresh_members()
        self.refresh_loans()
        self.refresh_returns()

    # ==================== CONTROLLER BUKU ====================
    def refresh_books(self, query=""):
        books = self.model.get_all_books(query)
        
        # Simpan mapping Judul -> Kode (Hanya yang stoknya ready)
        self.book_title_to_code = {b[1]: b[0] for b in books if b[4] > 0}
        book_titles = list(self.book_title_to_code.keys())

        view = self.view.frames[BookManagementView]
        for item in view.tree.get_children():
            view.tree.delete(item)
        for b in books:
            view.tree.insert("", "end", values=b)

        # Update combo buku di peminjaman
        borrow_v = self.view.frames[BorrowView]
        borrow_v.combo_book['values'] = book_titles

    def search_books(self, event):
        q = self.view.frames[BookManagementView].ent_search.get()
        self.refresh_books(q)

    def add_book(self):
        v = self.view.frames[BookManagementView]
        code, title, author, cat, stock = v.ent_code.get(), v.ent_title.get(), v.ent_author.get(), v.combo_category.get(), v.ent_stock.get()
        if not (code and title and author and cat and stock):
            messagebox.showwarning("Peringatan", "Semua kolom input buku harus diisi!")
            return
        try:
            self.model.add_book(code, title, author, cat, int(stock))
            messagebox.showinfo("Sukses", "Buku berhasil ditambahkan!")
            v.clear_form()
            self.refresh_books()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambah buku: {e}")

    def update_book(self):
        v = self.view.frames[BookManagementView]
        code, title, author, cat, stock = v.ent_code.get(), v.ent_title.get(), v.ent_author.get(), v.combo_category.get(), v.ent_stock.get()
        if not code:
            messagebox.showwarning("Peringatan", "Pilih data buku dari tabel dulu!")
            return
        try:
            self.model.update_book(code, title, author, cat, int(stock))
            messagebox.showinfo("Sukses", "Data buku berhasil diperbarui!")
            v.clear_form()
            self.refresh_books()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memperbarui buku: {e}")

    def delete_book(self):
        v = self.view.frames[BookManagementView]
        code = v.ent_code.get()
        if not code:
            messagebox.showwarning("Peringatan", "Pilih data buku dari tabel dulu!")
            return
        if messagebox.askyesno("Konfirmasi", "Yakin hapus buku ini?"):
            self.model.delete_book(code)
            v.clear_form()
            self.refresh_books()

    def on_book_select(self, event):
        v = self.view.frames[BookManagementView]
        selected = v.tree.selection()
        if selected:
            data = v.tree.item(selected[0])['values']
            v.clear_form()
            v.ent_code.insert(0, data[0])
            v.ent_code.config(state="disabled")
            v.ent_title.insert(0, data[1])
            v.ent_author.insert(0, data[2])
            v.combo_category.set(data[3])
            v.ent_stock.insert(0, data[4])

    # ==================== CONTROLLER ANGGOTA ====================
    def refresh_members(self, query=""):
        members = self.model.get_all_members(query)
        
        # Simpan mapping Nama -> ID Anggota
        self.member_name_to_id = {m[1]: m[0] for m in members}
        member_names = list(self.member_name_to_id.keys())

        view = self.view.frames[MemberManagementView]
        for item in view.tree.get_children():
            view.tree.delete(item)
        for m in members:
            view.tree.insert("", "end", values=m)

        # Update combobox anggota di Peminjaman
        self.view.frames[BorrowView].combo_member['values'] = member_names

    def search_members(self, event):
        q = self.view.frames[MemberManagementView].ent_search.get()
        self.refresh_members(q)

    def add_member(self):
        v = self.view.frames[MemberManagementView]
        m_id, name, email, phone = v.ent_id.get(), v.ent_name.get(), v.ent_email.get(), v.ent_phone.get()
        if not (m_id and name and email and phone):
            messagebox.showwarning("Peringatan", "Semua kolom input anggota harus diisi!")
            return
        try:
            self.model.add_member(m_id, name, email, phone)
            messagebox.showinfo("Sukses", "Anggota berhasil ditambahkan!")
            v.clear_form()
            self.refresh_members()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambah anggota: {e}")

    def update_member(self):
        v = self.view.frames[MemberManagementView]
        m_id, name, email, phone = v.ent_id.get(), v.ent_name.get(), v.ent_email.get(), v.ent_phone.get()
        if not m_id:
            messagebox.showwarning("Peringatan", "Pilih data anggota dari tabel dulu!")
            return
        try:
            self.model.update_member(m_id, name, email, phone)
            messagebox.showinfo("Sukses", "Data anggota berhasil diperbarui!")
            v.clear_form()
            self.refresh_members()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memperbarui anggota: {e}")

    def delete_member(self):
        v = self.view.frames[MemberManagementView]
        m_id = v.ent_id.get()
        if not m_id:
            messagebox.showwarning("Peringatan", "Pilih data anggota dari tabel dulu!")
            return
        if messagebox.askyesno("Konfirmasi", "Yakin hapus anggota ini?"):
            self.model.delete_member(m_id)
            v.clear_form()
            self.refresh_members()

    def on_member_select(self, event):
        v = self.view.frames[MemberManagementView]
        selected = v.tree.selection()
        if selected:
            data = v.tree.item(selected[0])['values']
            v.clear_form()
            v.ent_id.insert(0, data[0])
            v.ent_id.config(state="disabled")
            v.ent_name.insert(0, data[1])
            v.ent_email.insert(0, data[2])
            v.ent_phone.insert(0, data[3])

    # ==================== LIVE SEARCH AUTO FILTER ====================
    def _filter_combobox(self, event, combobox, master_list):
        if event.keysym in ("Up", "Down", "Return", "Escape", "Tab"):
            return
        typed = combobox.get().lower()
        if not typed:
            combobox['values'] = master_list
        else:
            filtered = [item for item in master_list if typed in item.lower()]
            combobox['values'] = filtered

    def on_typed_member_borrow(self, event):
        self._filter_combobox(event, self.view.frames[BorrowView].combo_member, list(self.member_name_to_id.keys()))

    def on_typed_book_borrow(self, event):
        self._filter_combobox(event, self.view.frames[BorrowView].combo_book, list(self.book_title_to_code.keys()))

    def on_typed_member_return(self, event):
        self._filter_combobox(event, self.view.frames[ReturnView].combo_member, list(self.active_borrower_name_to_id.keys()))

    # ==================== CONTROLLER PEMINJAMAN ====================
    def add_draft(self):
        v = self.view.frames[BorrowView]
        selected_title = v.combo_book.get()

        if selected_title not in self.book_title_to_code:
            messagebox.showwarning("Peringatan", "Pilih judul buku yang valid dari pilihan!")
            return

        if len(self.draft_books) >= 4:
            messagebox.showwarning("Batas Maksimal", "Maksimal 4 buku per transaksi!")
            return

        code = self.book_title_to_code[selected_title]
        if any(code == b[0] for b in self.draft_books):
            messagebox.showwarning("Peringatan", "Buku tersebut sudah ada di draf!")
            return

        self.draft_books.append((code, selected_title))
        v.list_draft.insert("end", f"📖 {selected_title}")
        v.combo_book.set("")

    def remove_draft(self):
        v = self.view.frames[BorrowView]
        sel = v.list_draft.curselection()
        if sel:
            idx = sel[0]
            v.list_draft.delete(idx)
            self.draft_books.pop(idx)

    def save_loan(self):
        v = self.view.frames[BorrowView]
        selected_member_name = v.combo_member.get()

        if selected_member_name not in self.member_name_to_id:
            messagebox.showwarning("Peringatan", "Pilih nama anggota yang terdaftar!")
            return

        if not self.draft_books:
            messagebox.showwarning("Peringatan", "Tambahkan minimal 1 buku ke draf!")
            return

        member_id = self.member_name_to_id[selected_member_name]
        try:
            duration = int(v.ent_borrow_days.get())
        except ValueError:
            duration = 7

        book_codes = [b[0] for b in self.draft_books]
        self.model.create_loan(member_id, book_codes, duration)
        messagebox.showinfo("Sukses", "Transaksi peminjaman berhasil disimpan!")

        # Reset form & refresh
        v.combo_member.set("")
        v.combo_book.set("")
        v.list_draft.delete(0, "end")
        self.draft_books.clear()

        self.refresh_all()

    def refresh_loans(self):
        v = self.view.frames[BorrowView]
        for item in v.tree.get_children():
            v.tree.delete(item)
        for loan in self.model.get_active_loans():
            v.tree.insert("", "end", values=loan)

    # ==================== CONTROLLER PENGEMBALIAN ====================
    def refresh_returns(self):
        # 1. Update tabel riwayat pengembalian
        v = self.view.frames[ReturnView]
        for item in v.tree_history.get_children():
            v.tree_history.delete(item)
        for ret in self.model.get_return_history():
            ret_display = list(ret)
            ret_display[7] = f"Rp {ret[7]:,}"
            v.tree_history.insert("", "end", values=ret_display)

        # 2. HANYA TAMPILKAN ANGGOTA YANG MEMILIKI PINJAMAN AKTIF
        active_borrowers = self.model.get_active_borrowers()
        self.active_borrower_name_to_id = {b[1]: b[0] for b in active_borrowers}
        v.combo_member['values'] = list(self.active_borrower_name_to_id.keys())

    def on_return_member_selected(self, event):
        v = self.view.frames[ReturnView]
        sel_name = v.combo_member.get()
        if sel_name in self.active_borrower_name_to_id:
            m_id = self.active_borrower_name_to_id[sel_name]
            loans = self.model.get_active_loans_by_member(m_id)
            
            list_loans = []
            for l in loans:
                codes = l[1].split(",")
                list_loans.append(f"Transaksi ID #{l[0]} ({len(codes)} Buku) - Tenggat: {l[3]}")
            v.combo_book['values'] = list_loans

    def process_return(self):
        v = self.view.frames[ReturnView]
        selected_loan = v.combo_book.get()
        if not selected_loan or "ID #" not in selected_loan:
            messagebox.showwarning("Peringatan", "Pilih transaksi peminjaman yang mau dikembalikan!")
            return

        loan_id = int(selected_loan.split("ID #")[1].split(" ")[0])
        if self.model.process_return(loan_id):
            messagebox.showinfo("Sukses", "Pengembalian buku berhasil diproses!")
            v.combo_member.set("")
            v.combo_book.set("")
            v.combo_book['values'] = []
            self.refresh_all()
        else:
            messagebox.showerror("Error", "Gagal memproses pengembalian.")


if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryController(root)
    root.mainloop()