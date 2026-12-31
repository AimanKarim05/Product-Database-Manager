import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).with_name('inventory_practice.db'))
cursor = conn.cursor()


def setup_database():
    cursor.execute('''CREATE TABLE IF NOT EXISTS Products (
        ID INTEGER PRIMARY KEY,
        Name TEXT NOT NULL,
        Category TEXT NOT NULL,
        Price REAL NOT NULL,
        Quantity INTEGER NOT NULL
    )''')
    cursor.execute('CREATE TABLE IF NOT EXISTS LabSetup (Initialized INTEGER)')
    if cursor.execute('SELECT * FROM LabSetup').fetchone() is None:
        cursor.executemany('INSERT INTO Products VALUES (?, ?, ?, ?, ?)', [
            (1, 'Laptop', 'Electronics', 900, 20),
            (2, 'Mouse', 'Accessories', 25, 100),
            (3, 'Keyboard', 'Accessories', 90, 75),
            (4, 'Monitor', 'Electronics', 315, 25),
            (5, 'Headphones', 'Audio', 100, 0),
            (6, 'Webcam', 'Electronics', 80, 25),
        ])
        cursor.execute('INSERT INTO LabSetup VALUES (1)')
    conn.commit()

def view_products():
    cursor.execute('SELECT * FROM Products ORDER BY ID')
    return cursor.fetchall()

def add_product(name, category, price, quantity):
    cursor.execute("INSERT INTO Products (Name, Category, Price, Quantity) VALUES (?, ?, ?, ?)", (name, category, price, quantity))
    conn.commit()

add_product("USB Cable", "Accessories", 15, 200)

def restock_product(product_id, amount):
    cursor.execute("UPDATE Products SET Quantity = Quantity + ? WHERE ID = ?", (amount, product_id))

    conn.commit()

restock_product(3, 50)

def update_price(product_id, new_price):
    cursor.execute("UPDATE Products SET Price = ? WHERE ID = ?", (new_price, product_id))

    conn.commit()

update_price(4, 280)

def delete_product(product_id):
    cursor.execute("DELETE FROM Products WHERE ID = ?", (product_id,)) #comma after to identify its a tuple

    conn.commit()

delete_product(5)

def search_category(category):
    cursor.execute("SELECT * FROM Products WHERE Category = ? ORDER BY Price DESC", (category,))
    result = cursor.fetchall()
    return result

category = search_category("Electronics")
print(category)

def sell_product(product_id, amount):
    cursor.execute("SELECT Quantity FROM Products WHERE ID = ?", (product_id,))
    result = cursor.fetchone()
    quantity = result[0]

    print(quantity)

sell_product(1, 5)

def display_products(products):
    if products is None:
        print('This function is not implemented yet.')
        return
    print(f'{"ID":<5}{"Name":<22}{"Category":<18}{"Price":>10}{"Quantity":>12}')
    print('-' * 67)
    for product_id, name, category, price, quantity in products:
        print(f'{product_id:<5}{name:<22}{category:<18}{price:>10.2f}{quantity:>12}')

def main():
    setup_database()
    while True:
        print('\n--- INVENTORY CRUD LAB ---')
        print('1. View products\n2. Add product\n3. Restock product\n4. Update price')
        print('5. Delete product\n6. Search category\n7. Sell product (bonus)\n0. Exit')
        choice = input('Choose an option: ').strip()
        try:
            if choice == '1':
                display_products(view_products())
            elif choice == '2':
                add_product(input('Name: '), input('Category: '), float(input('Price: ')), int(input('Quantity: ')))
            elif choice == '3':
                restock_product(int(input('Product ID: ')), int(input('Amount: ')))
            elif choice == '4':
                update_price(int(input('Product ID: ')), float(input('New price: ')))
            elif choice == '5':
                delete_product(int(input('Product ID: ')))
            elif choice == '6':
                display_products(search_category(input('Category: ')))
            elif choice == '7':
                sell_product(int(input('Product ID: ')), int(input('Amount: ')))
            elif choice == '0':
                break
            else:
                print('Invalid option.')
        except (ValueError, sqlite3.Error) as error:
            conn.rollback()
            print('Error:', error)


if __name__ == '__main__':
    try:
        main()
    finally:
        conn.close()
