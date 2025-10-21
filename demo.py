import operations

# Add novels
print(operations.add_book("NOV001", "Wuthering Heights", "Emily Brontë", "Fiction", 5))
print(operations.add_book("NOV002", "The Hobbit", "J.R.R. Tolkien", "Fantasy", 4))
print(operations.add_book("NOV003", "Foundation", "Isaac Asimov", "Sci-Fi", 6))
print(operations.add_book("NOV004", "The Handmaid's Tale", "Margaret Atwood", "Fiction", 4))

# Add members with local names
print(operations.add_member(1, "Jeremiah Dave", "jeremiah@local.sl"))
print(operations.add_member(2, "Amadu Coker", "amadu@local.sl"))
print(operations.add_member(3, "Fatima Bangura", "fatima@local.sl"))
print(operations.add_member(4, "Saidu Conteh", "saidu@local.sl"))
print(operations.add_member(5, "Mariama Kamara", "mariama@local.sl"))
print(operations.add_member(6, "Isata Koroma", "isata@local.sl"))

# Borrow novels
print(operations.borrow_book("NOV001", 1))  # Success
print(operations.borrow_book("NOV002", 1))  # Success
print(operations.borrow_book("NOV003", 1))  # Success
print(operations.borrow_book("NOV004", 1))  # Success
print(operations.borrow_book("NOV003", 1))  # Fail: Limit
print(operations.borrow_book("NOV005", 1))  # Fail: Not found

# Reserve novels
print(operations.reserve_book("NOV001", 2))  # Success
print(operations.reserve_book("NOV001", 2))  # Fail: Already reserved
print(operations.reserve_book("NOV003", 2))  # Success
print(operations.reserve_book("NOV003", 3))  # Success
print(operations.reserve_book("NOV003", 4))  # Fail: Limit

# Return with reservation
#print(operations.return_book("NOV001", 1))  # Success, reserved for 2
print(operations.borrow_book("NOV001", 2))  # Success from reservation

# Search novels
print(operations.search_book("Wuthering"))
print(operations.search_book(""))  # Fail: Empty

# Update novel
print(operations.update_book("NOV001", title="Wuthering Heights Updated", total_copies=6))
print(operations.update_book("NOV001", genre="Mystery"))  # Fail: Invalid genre

# Delete novel
print(operations.delete_book("NOV001"))  # Fail: Reserved
print(operations.delete_book("NOV005"))  # Fail: Not found