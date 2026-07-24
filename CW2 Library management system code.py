from datetime import datetime, timedelta
import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    username TEXT,
    password TEXT,
    name TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS library_items (
    item_id TEXT PRIMARY KEY,
    title TEXT,
    author TEXT,
    type TEXT,
    extra TEXT,
    is_borrowed INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowed_items (
    borrow_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    item_id TEXT,
    borrow_date TEXT,
    due_date TEXT,
    return_date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowed_items (
    borrow_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    item_id TEXT,
    borrow_date TEXT,
    due_date TEXT,
    return_date TEXT
)
""")


conn.commit()   




#classes

class User:
    def __init__(self, user_id, username, password, name):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.name = name

    def login(self, password):
        return self.password == password
    
class Borrower(User):
    def __init__(self, user_id, username, password, name):
        super().__init__(user_id, username, password, name)
        self.borrowed_items = []
        self.fine_balance = 0.0

class Administrator(User):
    def __init__(self, user_id, username, password, name):
        super().__init__(user_id, username, password, name)


borrower1 = Borrower("B001", "borrower1", "borrow123", "Jake Muller")
admin1 = Administrator("A001", "admin1", "admin123", "Sherry Birkin")

users = [borrower1, admin1]


cursor.execute("""
INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?, ?)
""", ("B001", "borrower1", "borrow123", "Jake Muller", "borrower"))

cursor.execute("""
INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?, ?)
""", ("A001", "admin1", "admin123", "Sherry Birkin", "admin"))

conn.commit()



def login_system():
    print("\n=== SOLA Login System ===")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    cursor.execute("""
    SELECT * FROM users WHERE username=? AND password=?
    """, (username, password))

    result = cursor.fetchone()

    if result:
        user_id, username, password, name, role = result

        print(f"\nWelcome, {name}!")
        print(f"Logged in as: {role}")

        if role == "borrower":
            return Borrower(user_id, username, password, name)
        else:
            return Administrator(user_id, username, password, name)

    else:
        print("Invalid Username or Password.")
        return None



class LibraryItem:
    def __init__(self, item_id, title, author):
        self.item_id = item_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def display_details(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        print(f"ID: {self.item_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")

class Book(LibraryItem):
    def __init__(self, item_id, title, author, genre):
        super().__init__(item_id, title, author)
        self.genre = genre

class Periodical(LibraryItem):
    def __init__(self, item_id, title, author, issue_number):
        super().__init__(item_id, title, author)
        self.issue_number = issue_number

class AudioBook(LibraryItem):
    def __init__(self, item_id, title, author, duration):
        super().__init__(item_id, title, author)
        self.duration = duration



class TreeNode:
    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None



class LibraryTree:
    def __init__(self):
        self.root = None

    def insert(self, item):
        if self.root is None:
            self.root = TreeNode(item)
        else:
            self._insert(self.root, item)

    def _insert(self, node, item):
        if item.title < node.item.title:
            if node.left is None:
                node.left = TreeNode(item)
            else:
                self._insert(node.left, item)
        else:
            if node.right is None:
                node.right = TreeNode(item)
            else:
                self._insert(node.right, item)

    def display_in_order(self):
        self._display(self.root)

    def _display(self, node):
        if node:
            self._display(node.left)
            node.item.display_details()
            print("=" * 30)
            self._display(node.right)




book1 = Book("BK001", "The Fox and the Devil", "Kiersten White", "Horror")
book2 = Book("BK002", "The Lord of the Rings", "J.R.R. Tolkien", "Adventure")
book3 = Book("BK003", "How to Train Your Dragon", "Cressida Cowell", "Fantasy, Adventure")
book4 = Book("BK004", "The Hobbit", "J.R.R Tolkien", "Fantasy, Adventure")

periodical1 = Periodical("PD001", "National Geographic", "Various Authors", "March 2026")

audiobook1 = AudioBook("AB001", "Atomic Habits", "James Clear", "5 hours")
  


library_data = [
    ("BK001", "The Fox and the Devil", "Kiersten White", "Book", "Horror", 0),
    ("BK002", "The Lord of the Rings", "J.R.R. Tolkien", "Book", "Adventure", 0),
    ("BK003", "How to Train Your Dragon", "Cressida Cowell", "Book", "Fantasy", 0),
    ("BK004", "The Hobbit", "J.R.R Tolkien", "Book", "Fantasy", 0),
    ("PD001", "National Geographic", "Various Authors", "Periodical", "March 2026", 0),
    ("AB001", "Atomic Habits", "James Clear", "AudioBook", "5 hours", 0)
]

cursor.executemany("""
INSERT OR IGNORE INTO library_items VALUES (?, ?, ?, ?, ?, ?)
""", library_data)

conn.commit()



library_tree = LibraryTree()

library_tree.insert(book1)
library_tree.insert(book2)
library_tree.insert(book3)
library_tree.insert(book4)
library_tree.insert(periodical1)
library_tree.insert(audiobook1)


class BorrowerNode:
    def __init__(self, borrower):
        self.borrower = borrower
        self.prev = None
        self.next = None



class BorrowerList:   
    def __init__(self):
        self.head = None

    def add_borrower(self, borrower):
        new_node = BorrowerNode(borrower)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def display_all(self):
        current = self.head
        while current:
            b = current.borrower
            print(f"ID: {b.user_id}")
            print(f"Name: {b.name}")
            print(f"Username: {b.username}")
            print("-" * 30)
            current = current.next




#functions

def display_all_items(tree):
    print("\n=== Library Collection (Sorted) ===")
    tree.display_in_order()



def search_item(items):
    keyword = input("Enter title to search: ").lower()
    found = False

    for item in items:
        if keyword in item.title.lower():
            item.display_details()
            print("-" * 30)
            found = True

    if not found:
        print("No matching item found.")



def borrow_item(borrower, items):
    item_id = input("Enter Item ID to borrow: ").upper()

    for item in items:
        if item.item_id == item_id:
            if not item.is_borrowed:
                item.is_borrowed = True
                item.borrow_date = datetime.now()
                item.due_date = item.borrow_date + timedelta(days=1)

                borrower.borrowed_items.append(item)

                cursor.execute("""
                INSERT INTO borrowed_items (user_id, item_id, borrow_date, due_date, return_date)
                VALUES (?, ?, ?, ?, NULL)
                """, (
                    borrower.user_id,
                    item_id,
                    item.borrow_date.strftime("%Y-%m-%d"),
                    item.due_date.strftime("%Y-%m-%d")
                ))

                cursor.execute("""
                UPDATE library_items SET is_borrowed = 1 WHERE item_id = ?
                """, (item_id,))

                conn.commit()

                print(f"{item.title} has been borrowed successfully.")
                print(f"Due Date: {item.due_date.strftime('%d-%m-%Y')}")
            else:
                print("This item is already borrowed.")
            return

    print("Item not found.")



def return_item(borrower):
    item_id = input("Enter Item ID to return: ").upper()

    cursor.execute("""
    SELECT due_date
    FROM borrowed_items
    WHERE user_id = ?
    AND item_id = ?
    AND return_date IS NULL
    """, (borrower.user_id, item_id))

    result = cursor.fetchone()

    if result:
        due_date_str = result[0]

        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
        return_date = datetime.now()

        if return_date > due_date:
            late_days = (return_date - due_date).days
            fine = late_days * 1.0
            borrower.fine_balance += fine

            print(f"Late return: {late_days} day(s)")
            print(f"Fine charged: ${fine:.2f}")

        cursor.execute("""
        UPDATE borrowed_items
        SET return_date = ?
        WHERE user_id = ?
        AND item_id = ?
        AND return_date IS NULL
        """, (
            return_date.strftime("%Y-%m-%d"),
            borrower.user_id,
            item_id
        ))

        cursor.execute("""
        UPDATE library_items
        SET is_borrowed = 0
        WHERE item_id = ?
        """, (item_id,))

        conn.commit()

        print("Item returned successfully.")

    else:
        print("You have not borrowed this item.")



def view_borrowed_items(borrower):
    print("\n=== Your Borrowed Items ===")

    cursor.execute("""
    SELECT library_items.title,
           library_items.item_id,
           borrowed_items.due_date
    FROM borrowed_items
    JOIN library_items
    ON borrowed_items.item_id = library_items.item_id
    WHERE borrowed_items.user_id = ?
    AND borrowed_items.return_date IS NULL
    """, (borrower.user_id,))

    results = cursor.fetchall()

    if not results:
        print("You have not borrowed any items.")
        return

    for title, item_id, due_date in results:
        print(f"Title: {title}")
        print(f"Item ID: {item_id}")
        print(f"Due Date: {due_date}")
        print("-" * 30)



def add_library_item(items):
    print("\n=== Add New Library Item ===")
    item_type = input("Enter item type (Book/Periodical/AudioBook): ").lower()

    item_id = input("Enter Item ID: ").upper()
    title = input("Enter Title: ")
    author = input("Enter Author: ")

    if item_type == "book":
        genre = input("Enter Genre: ")
        new_item = Book(item_id, title, author, genre)

    elif item_type == "periodical":
        issue_number = input("Enter Issue Number: ")
        new_item = Periodical(item_id, title, author, issue_number)

    elif item_type == "audiobook":
        duration = input("Enter Duration: ")
        new_item = AudioBook(item_id, title, author, duration)

    else:
        print("Invalid item type.")
        return

    items.append(new_item)
    print(f"{title} has been added successfully.")



def remove_library_item(items):
    item_id = input("Enter Item ID to remove: ").upper()

    for item in items:
        if item.item_id == item_id:
            if item.is_borrowed:
                print("Cannot remove an item that is currently borrowed.")
            else:
                items.remove(item)
                print(f"{item.title} has been removed successfully.")
            return

    print("Item not found.")



def update_library_item(items):
    item_id = input("Enter Item ID to update: ").upper()

    for item in items:
        if item.item_id == item_id:
            print(f"\nUpdating: {item.title}")

            item.title = input("Enter new title: ")
            item.author = input("Enter new author: ")

            if isinstance(item, Book):
                item.genre = input("Enter new genre: ")

            elif isinstance(item, Periodical):
                item.issue_number = input("Enter new issue number: ")

            elif isinstance(item, AudioBook):
                item.duration = input("Enter new duration: ")

            print("Item updated successfully.")
            return

    print("Item not found.")




def search_library_items(items):
    keyword = input("Enter title or author to search: ").lower()

    found = False

    for item in items:
        if keyword in item.title.lower() or keyword in item.author.lower():
            item.display_details()
            print("-" * 30)
            found = True

    if not found:
        print("No matching items found.")



def display_all_borrowers(borrowers):
    print("\n=== Registered Borrowers ===")

    for borrower in borrowers:
        print(f"Borrower ID: {borrower.user_id}")
        print(f"Name: {borrower.name}")
        print(f"Username: {borrower.username}")

        cursor.execute("""
        SELECT library_items.title,
               library_items.item_id,
               borrowed_items.due_date
        FROM borrowed_items
        JOIN library_items
        ON borrowed_items.item_id = library_items.item_id
        WHERE borrowed_items.user_id = ?
        AND borrowed_items.return_date IS NULL
        """, (borrower.user_id,))

        borrowed_books = cursor.fetchall()

        if borrowed_books:
            print("Borrowed Items:")

            for title, item_id, due_date in borrowed_books:
                print(f"- {title} ({item_id})")
                print(f"  Due Date: {due_date}")

        else:
            print("Borrowed Items: None")

        print(f"Outstanding Fine: ${borrower.fine_balance:.2f}")
        print("-" * 30)



def view_fine_balance(borrower):
    print(f"Outstanding Fine: ${borrower.fine_balance:.2f}")





def main_menu(current_user, library_tree, borrowers):
    while True:
        print("\n=== SOLA Library Management System ===")
        print("1. View All Library Items")
        print("2. Search Library Items")
        print("3. Borrow Item")
        print("4. Return Item")

        if isinstance(current_user, Administrator):
            print("5. Add New Library Item")
            print("6. Remove Library Item")
            print("7. Update Library Item")
            print("8. View All Borrowers")
            print("9. Logout")
        else:
            print("5. View My Borrowed Items")
            print("6. View Fine Balance")
            print("7. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_all_items(library_tree)


        elif choice == "2":
            search_library_items(library_items)


        elif choice == "3":
            if isinstance(current_user, Borrower):
                borrow_item(current_user, library_items)
            else:
                print("Administrators cannot borrow items.")


        elif choice == "4":
            if isinstance(current_user, Borrower):
                return_item(current_user)
            else:
                print("Administrators cannot return items.")


        elif choice == "5":
            if isinstance(current_user, Administrator):
                add_library_item(library_items)
                library_tree=LibraryTree()
                for item in library_items:
                    library_tree.insert(item)
            else:
                view_borrowed_items(current_user)


        elif choice == "6":
            if isinstance(current_user, Administrator):
                remove_library_item(library_items)
                library_tree=LibraryTree()
                for item in library_items:
                    library_tree.insert(item)
            else:
                view_fine_balance(current_user)


        elif choice == "7":
            if isinstance(current_user, Administrator):
                update_library_item(library_items)
                library_tree=LibraryTree()
                for item in library_items:
                    library_tree.insert(item)
            else:
                print("Logging out...")
                break


        elif choice == "8" and isinstance(current_user, Administrator):
            display_all_borrowers(borrowers)


        elif choice == "9" and isinstance(current_user, Administrator):
            print("Logging out...")
            break

        else:
            print("Invalid choice. Please try again.")




library_items = [book1, book2, book3, book4, periodical1, audiobook1]

library_tree = LibraryTree()
for item in library_items:
    library_tree.insert(item)

borrowers = [borrower1]

while True:
    current_user = login_system()

    if current_user:
        main_menu(current_user, library_tree, borrowers)