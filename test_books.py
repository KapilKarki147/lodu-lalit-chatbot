import sys
import os
sys.path.insert(0, r'c:\Users\Vedant\Downloads\chai\backend')

from app.data_manager import DataManager

# Create instance and load books
dm = DataManager()
books = dm.get_all_books()

print(f"✅ Loaded {len(books)} books from CSV")
print(f"\nFirst 3 books:")
for i, book in enumerate(books[:3], 1):
    print(f"{i}. {book['title']} by {book['author']} ({book['category']})")
