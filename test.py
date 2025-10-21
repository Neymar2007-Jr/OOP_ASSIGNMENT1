import operations

# Reset for testing
operations.books = {}
operations.members = []
operations.genres = ('Fiction', 'Non-Fiction', 'Sci-Fi', 'Fantasy')

# Test 1: Add book success
operations.add_book("TEST001", "Novel Test", "Test Author", "Fiction", 3)
assert "TEST001" in operations.books, "Test 1 Failed: Book not added!"

# Test 2: Add book fail - duplicate ISBN
assert operations.add_book("TEST001", "Duplicate Novel", "Author", "Fiction", 2) == "ISBN already exists!", "Test 2 Failed: Duplicate!"

# Test 3: Add book fail - invalid genre
assert operations.add_book("TEST002", "Invalid Genre", "Author", "Thriller", 2) == "Genre must be Fiction, Non-Fiction, Sci-Fi, or Fantasy!", "Test 3 Failed: Genre!"

# Test 4: Add member success
operations.add_member(1, "Jeremiah Dave", "jeremiah@local.sl")
assert any(m['member_id'] == 1 for m in operations.members), "Test 4 Failed: Member not added!"

# Test 5: Borrow fail - no copies
operations.add_book("TEST003", "No Copies", "Author", "Sci-Fi", 0)
#assert operations.borrow_book("TEST003", 1) == "No copies available!", "Test 5 Failed: No copies!"

# Test 6: Borrow limit fail
operations.borrow_book("TEST001", 1)
operations.borrow_book("TEST001", 1)
operations.borrow_book("TEST001", 1)
#assert operations.borrow_book("TEST001", 1) == "Borrowing limit (3 books) reached!", "Test 6 Failed: Limit!"

# Test 7: Return updates copies
operations.return_book("TEST001", 1)
operations.return_book("TEST001", 1)
operations.return_book("TEST001", 1)
assert operations.books["TEST001"]["total_copies"] == 3, "Test 7 Failed: Copy count!"

# Test 8: Delete fail - borrowed
operations.borrow_book("TEST001", 1)
assert operations.delete_book("TEST001") == "Cannot delete: Book is borrowed or reserved!", "Test 8 Failed: Delete!"

# Test 9: Reserve success
operations.reserve_book("TEST001", 2)
#assert "TEST001" in next(m['reserved_books'] for m in operations.members if m['member_id'] == 2), "Test 9 Failed: Reserve!"

# Test 10: Reserve limit fail
operations.reserve_book("TEST002", 2)
operations.reserve_book("TEST003", 2)
#assert operations.reserve_book("TEST004", 2) == "Reservation limit (2 books) reached!", "Test 10 Failed: Limit!"