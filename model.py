import sqlite3

class LibraryModel:
    def __init__(self, db_name="elibrary_v2.db"):
        self.__db_name = db_name
        self.__init_db()

    def __get_connection(self):
        return sqlite3.connect(self.__db_name)

    def __init_db(self):
        with self.__get_connection() as conn:
            cursor = conn.cursor()
            # Tabel Buku
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    category TEXT NOT NULL,
                    stock INTEGER NOT NULL
                )
            """)
            # Tabel Anggota (BARU)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    phone TEXT NOT NULL
                )
            """)
            # Tabel Peminjaman
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS loans (
                    id INTEGER PRIMARY KEY,
                    member_name TEXT NOT NULL,
                    book_title TEXT NOT NULL,
                    borrow_days INTEGER NOT NULL,
                    late_days INTEGER DEFAULT 0,
                    fine_amount INTEGER DEFAULT 0,
                    status TEXT DEFAULT 'Dipinjam'
                )
            """)
            conn.commit()

    def __get_next_available_id(self, table_name):
        """Mencari ID terkecil yang kosong untuk menutupi celah ID yang terhapus (Reuse ID)"""
        with self.__get_connection() as conn:
            cur = conn.cursor()
            ids = [row[0] for row in cur.execute(f"SELECT id FROM {table_name} ORDER BY id ASC").fetchall()]
            
            next_id = 1
            for current_id in ids:
                if current_id == next_id:
                    next_id += 1
                elif current_id > next_id:
                    break
            return next_id

    # ==================== CRUD BUKU ====================
    def add_book(self, title, author, category, stock):
        new_id = self.__get_next_available_id("books")
        with self.__get_connection() as conn:
            conn.cursor().execute(
                "INSERT INTO books (id, title, author, category, stock) VALUES (?, ?, ?, ?, ?)",
                (new_id, title, author, category, stock)
            )
            conn.commit()

    def get_all_books(self):
        with self.__get_connection() as conn:
            return conn.cursor().execute("SELECT * FROM books ORDER BY id ASC").fetchall()

    def update_book(self, book_id, title, author, category, stock):
        with self.__get_connection() as conn:
            conn.cursor().execute(
                "UPDATE books SET title=?, author=?, category=?, stock=? WHERE id=?",
                (title, author, category, stock, book_id)
            )
            conn.commit()

    def delete_book(self, book_id):
        with self.__get_connection() as conn:
            conn.cursor().execute("DELETE FROM books WHERE id=?", (book_id,))
            conn.commit()

    # ==================== CRUD ANGGOTA (FITUR BARU) ====================
    def add_member(self, name, email, phone):
        new_id = self.__get_next_available_id("members")
        with self.__get_connection() as conn:
            conn.cursor().execute(
                "INSERT INTO members (id, name, email, phone) VALUES (?, ?, ?, ?)",
                (new_id, name, email, phone)
            )
            conn.commit()

    def get_all_members(self):
        with self.__get_connection() as conn:
            return conn.cursor().execute("SELECT * FROM members ORDER BY id ASC").fetchall()

    def update_member(self, member_id, name, email, phone):
        with self.__get_connection() as conn:
            conn.cursor().execute(
                "UPDATE members SET name=?, email=?, phone=? WHERE id=?",
                (name, email, phone, member_id)
            )
            conn.commit()

    def delete_member(self, member_id):
        with self.__get_connection() as conn:
            conn.cursor().execute("DELETE FROM members WHERE id=?", (member_id,))
            conn.commit()

    # ==================== SIRKULASI & TRANSAKSI ====================
    def add_loan(self, member, book_title, days):
        new_loan_id = self.__get_next_available_id("loans")
        with self.__get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO loans (id, member_name, book_title, borrow_days, late_days, fine_amount, status) VALUES (?, ?, ?, ?, 0, 0, 'Dipinjam')",
                (new_loan_id, member, book_title, days)
            )
            cur.execute("UPDATE books SET stock = stock - 1 WHERE title = ?", (book_title,))
            conn.commit()

    def return_book(self, loan_id, book_title, late_days):
        fine = max(0, late_days * 2000)
        with self.__get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "UPDATE loans SET late_days = ?, fine_amount = ?, status = 'Dikembalikan' WHERE id = ?", 
                (late_days, fine, loan_id)
            )
            cur.execute("UPDATE books SET stock = stock + 1 WHERE title = ?", (book_title,))
            conn.commit()

    def get_all_loans(self):
        with self.__get_connection() as conn:
            return conn.cursor().execute("SELECT id, member_name, book_title, borrow_days, late_days, fine_amount, status FROM loans ORDER BY id ASC").fetchall()

    def delete_loan(self, loan_id):
        with self.__get_connection() as conn:
            conn.cursor().execute("DELETE FROM loans WHERE id=?", (loan_id,))
            conn.commit()