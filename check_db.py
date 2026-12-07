import sqlite3

conn = sqlite3.connect('clothing_shop.db')
cursor = conn.cursor()

# Check tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print('Tables in database:', [t[0] for t in tables])

# Check users
cursor.execute("SELECT COUNT(*) FROM users")
user_count = cursor.fetchone()[0]
print('Users in database:', user_count)

# Check categories
cursor.execute("SELECT COUNT(*), name FROM categories GROUP BY name")
categories = cursor.fetchall()
print('Categories in database:', len(categories))
for count, name in categories:
    print(f'  - {name}')

# Check clothing items
cursor.execute("SELECT COUNT(*), name, description FROM clothing")
clothing_result = cursor.fetchone()
print(f'Clothing items in database: {clothing_result[0]}')

# Check if description column exists and has data
cursor.execute("PRAGMA table_info(clothing)")
columns = cursor.fetchall()
column_names = [col[1] for col in columns]
print('Clothing table columns:', column_names)

if 'description' in column_names:
    cursor.execute("SELECT COUNT(*) FROM clothing WHERE description IS NOT NULL AND description != ''")
    items_with_desc = cursor.fetchone()[0]
    print(f'Clothing items with descriptions: {items_with_desc}')

    # Show first few items with descriptions
    cursor.execute("SELECT name, description FROM clothing WHERE description IS NOT NULL AND description != '' LIMIT 3")
    items = cursor.fetchall()
    if items:
        print('Sample items with descriptions:')
        for name, desc in items:
            print(f'  - {name}: {desc[:100]}...')
else:
    print('Description column not found in clothing table')

conn.close()