import sqlite3
import os
from datetime import datetime, timedelta

class LibraryModel:
    def __init__(self, db_name="library.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Tabel Buku
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    code TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    category TEXT NOT NULL,
                    stock INTEGER NOT NULL
                )
            ''')

            # Tabel Anggota
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS members (
                    member_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT UNIQUE NOT NULL
                )
            ''')

            # Tabel Peminjaman (Digabung per transaksi/anggota)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS loans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    member_id TEXT NOT NULL,
                    book_codes TEXT NOT NULL,
                    borrow_date TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'DIPINJAM',
                    FOREIGN KEY (member_id) REFERENCES members (member_id)
                )
            ''')

            # Tabel Riwayat Pengembalian
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS returns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    loan_id INTEGER NOT NULL,
                    member_name TEXT NOT NULL,
                    book_titles TEXT NOT NULL,
                    borrow_date TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    return_date TEXT NOT NULL,
                    late_days INTEGER NOT NULL,
                    fine INTEGER NOT NULL,
                    FOREIGN KEY (loan_id) REFERENCES loans (id)
                )
            ''')
            conn.commit()

    # ==================== MANAJEMEN BUKU ====================
    def add_book(self, code, title, author, category, stock):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?, ?)", (code, title, author, category, stock))
            conn.commit()

    def update_book(self, code, title, author, category, stock):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET title=?, author=?, category=?, stock=? WHERE code=?", 
                           (title, author, category, stock, code))
            conn.commit()

    def delete_book(self, code):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM books WHERE code=?", (code,))
            conn.commit()

    def get_all_books(self, search_query=""):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if search_query:
                q = f"%{search_query}%"
                cursor.execute("SELECT * FROM books WHERE code LIKE ? OR title LIKE ? OR author LIKE ?", (q, q, q))
            else:
                cursor.execute("SELECT * FROM books")
            return cursor.fetchall()

    # ==================== MANAJEMEN ANGGOTA ====================
    def add_member(self, member_id, name, email, phone):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO members VALUES (?, ?, ?, ?)", (member_id, name, email, phone))
            conn.commit()

    def update_member(self, member_id, name, email, phone):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE members SET name=?, email=?, phone=? WHERE member_id=?", 
                           (name, email, phone, member_id))
            conn.commit()

    def delete_member(self, member_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM members WHERE member_id=?", (member_id,))
            conn.commit()

    def get_all_members(self, search_query=""):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if search_query:
                q = f"%{search_query}%"
                cursor.execute("SELECT * FROM members WHERE member_id LIKE ? OR name LIKE ? OR phone LIKE ?", (q, q, q))
            else:
                cursor.execute("SELECT * FROM members")
            return cursor.fetchall()

    # ==================== TRANSAKSI PEMINJAMAN ====================
    def create_loan(self, member_id, book_codes, duration_days=7):
        today = datetime.now()
        due = today + timedelta(days=duration_days)
        
        borrow_str = today.strftime("%Y-%m-%d")
        due_str = due.strftime("%Y-%m-%d")
        codes_str = ",".join(book_codes)

        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Kurangi stok setiap buku yang dipinjam
            for code in book_codes:
                cursor.execute("UPDATE books SET stock = stock - 1 WHERE code = ? AND stock > 0", (code,))
            
            cursor.execute('''
                INSERT INTO loans (member_id, book_codes, borrow_date, due_date, status)
                VALUES (?, ?, ?, ?, 'DIPINJAM')
            ''', (member_id, codes_str, borrow_str, due_str))
            conn.commit()

    def get_active_loans(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT l.id, m.name, l.book_codes, l.borrow_date, l.due_date, l.status
                FROM loans l
                JOIN members m ON l.member_id = m.member_id
                WHERE l.status = 'DIPINJAM'
            ''')
            rows = cursor.fetchall()
            
            # Format tampilan judul buku
            result = []
            for loan_id, m_name, codes_str, b_date, d_date, status in rows:
                codes = codes_str.split(",")
                titles = []
                for c in codes:
                    cursor.execute("SELECT title FROM books WHERE code = ?", (c,))
                    b = cursor.fetchone()
                    if b:
                        titles.append(b[0])
                titles_formatted = ", ".join(titles)
                result.append((loan_id, m_name, titles_formatted, b_date, d_date, status))
            return result

    def get_active_loans_by_member(self, member_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, book_codes, borrow_date, due_date FROM loans WHERE member_id = ? AND status = 'DIPINJAM'", (member_id,))
            return cursor.fetchall()

    # ==================== TRANSAKSI PENGEMBALIAN ====================
    def process_return(self, loan_id):
        today = datetime.now()
        return_str = today.strftime("%Y-%m-%d")

        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT l.member_id, m.name, l.book_codes, l.borrow_date, l.due_date 
                FROM loans l 
                JOIN members m ON l.member_id = m.member_id 
                WHERE l.id = ?
            ''', (loan_id,))
            loan_data = cursor.fetchone()
            
            if not loan_data:
                return False

            m_id, m_name, codes_str, b_date_str, d_date_str = loan_data
            codes = codes_str.split(",")

            # Kembalikan stok buku
            titles = []
            for c in codes:
                cursor.execute("UPDATE books SET stock = stock + 1 WHERE code = ?", (c,))
                cursor.execute("SELECT title FROM books WHERE code = ?", (c,))
                b = cursor.fetchone()
                if b:
                    titles.append(b[0])

            # Hitung denda (Rp 2.000 per hari keterlambatan)
            due_dt = datetime.strptime(d_date_str, "%Y-%m-%d")
            late_days = (today - due_dt).days
            if late_days < 0:
                late_days = 0
            fine = late_days * 2000

            # Update status peminjaman
            cursor.execute("UPDATE loans SET status = 'DIKEMBALIKAN' WHERE id = ?", (loan_id,))

            # Catat riwayat pengembalian
            cursor.execute('''
                INSERT INTO returns (loan_id, member_name, book_titles, borrow_date, due_date, return_date, late_days, fine)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (loan_id, m_name, ", ".join(titles), b_date_str, d_date_str, return_str, late_days, fine))

            conn.commit()
            return True

    def get_return_history(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, member_name, book_titles, borrow_date, due_date, return_date, late_days, fine FROM returns ORDER BY id DESC")
            return cursor.fetchall()

    # Tambahkan di class LibraryModel di model.py:
    def get_active_borrowers(self):
        """Mengambil hanya anggota yang saat ini memiliki peminjaman aktif (status DIPINJAM)"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT DISTINCT m.member_id, m.name 
                FROM loans l
                JOIN members m ON l.member_id = m.member_id
                WHERE l.status = 'DIPINJAM'
            ''')
            return cursor.fetchall()