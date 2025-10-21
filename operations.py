books = {}
members = []
genres = ('Fiction', 'Non-Fiction', 'Sci-Fi', 'Fantasy')

def add_book(ISBN, title, author, genre, total_copies):
    if not all([ISBN, title, author, genre]) or total_copies < 1:
        return "All fields required, total copies at least 1!"
    if ISBN in books:
        return "ISBN already exists!"
    if genre not in genres:
        return "Genre must be Fiction, Non-Fiction, Sci-Fi, or Fantasy!"
    books[ISBN] = {'title': title, 'author': author, 'genre': genre, 'total_copies': total_copies, 'reservations': []}
    return "Book added!"

def add_member(member_id, name, email):
    if not name or not email:
        return "Name and email required!"
    for member in members:
        if member['member_id'] == member_id:
            return "Member ID already exists!"
    members.append({'member_id': member_id, 'name': name, 'email': email, 'borrowed_books': [], 'reserved_books': []})
    return "Member added!"

def search_book(keyword):
    if not keyword:
        return "Keyword required!"
    results = []
    for ISBN, details in books.items():
        if keyword.lower() in details['title'].lower() or keyword.lower() in details['author'].lower():
            results.append({'ISBN': ISBN, 'title': details['title'], 'author': details['author'], 'genre': details['genre'], 'total_copies': details['total_copies']})
    return results if results else "No books found!"

def update_book(ISBN, **details):
    if ISBN not in books:
        return "ISBN not found!"
    if 'genre' in details and details['genre'] not in genres:
        return "Invalid genre!"
    if 'total_copies' in details and details['total_copies'] < 0:
        return "Total copies cannot be negative!"
    books[ISBN].update(details)
    return "Book updated!"

def delete_book(ISBN):
    if ISBN not in books:
        return "ISBN not found!"
    for member in members:
        if ISBN in member['borrowed_books'] or ISBN in member['reserved_books']:
            return "Cannot delete: Book is borrowed or reserved!"
    del books[ISBN]
    return "Book deleted!"

def borrow_book(ISBN, member_id):
    if ISBN not in books:
        return "ISBN not found!"
    if books[ISBN]['total_copies'] < 1:
        return "No copies available!"
    member = next((m for m in members if m['member_id'] == member_id), None)
    if not member:
        return "Member not found!"
    if len(member['borrowed_books']) >= 3:
        return "Borrowing limit (3 books) reached!"
    member['borrowed_books'].append(ISBN)
    books[ISBN]['total_copies'] -= 1
    if ISBN in books[ISBN]['reservations']:
        books[ISBN]['reservations'].remove(member_id)
    return "Book borrowed!"

def return_book(ISBN, member_id):
    if ISBN not in books:
        return "ISBN not found!"
    member = next((m for m in members if m['member_id'] == member_id), None)
    if not member:
        return "Member not found!"
    if ISBN not in member['borrowed_books']:
        return "Book not borrowed by member!"
    member['borrowed_books'].remove(ISBN)
    books[ISBN]['total_copies'] += 1
    if books[ISBN]['reservations']:
        next_member = books[ISBN]['reservations'].pop(0)
        member['reserved_books'].remove(ISBN)
        return f"Book returned, reserved for member {next_member}!"
    return "Book returned!"

def reserve_book(ISBN, member_id):
    if ISBN not in books:
        return "ISBN not found!"
    member = next((m for m in members if m['member_id'] == member_id), None)
    if not member:
        return "Member not found!"
    if len(member['reserved_books']) >= 2:
        return "Reservation limit (2 books) reached!"
    if ISBN in member['reserved_books']:
        return "Already reserved!"
    books[ISBN]['reservations'].append(member_id)
    member['reserved_books'].append(ISBN)
    return "Book reserved!"