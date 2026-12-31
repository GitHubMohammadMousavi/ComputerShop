
import sqlite3
import json
from product import Product


def connect_db():
    return sqlite3.connect("shop.db")


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_product(name, price, stock):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM products WHERE name = ?",
        (name,)
    )

    if cursor.fetchone():
        connection.close()
        return False

    cursor.execute("""
        INSERT INTO products (name, price, stock)
        VALUES (?, ?, ?)
    """, (name, price, stock))

    connection.commit()
    connection.close()

    return True


def get_products():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    products = []

    for row in rows:
        product = Product(
            name=row[1],
            price=row[2],
            stock=row[3],
            product_id=row[0]
        )
        products.append(product)

    connection.close()
    return products


def search_product(product_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    )

    row = cursor.fetchone()
    connection.close()

    if row:
        return Product(
            name=row[1],
            price=row[2],
            stock=row[3],
            product_id=row[0]
        )

    return None


def update_product(product_id, new_price, new_stock):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE products
        SET price = ?, stock = ?
        WHERE id = ?
    """, (new_price, new_stock, product_id))

    connection.commit()
    updated_rows = cursor.rowcount
    connection.close()

    return updated_rows


def delete_product(product_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    connection.commit()
    deleted_rows = cursor.rowcount
    connection.close()

    return deleted_rows


def import_products_from_json():
    try:
        with open("products.json", "r") as file:
            data = json.load(file)

        imported_count = 0

        for item in data:
            result = add_product(
                item["name"],
                item["price"],
                item["stock"]
            )

            if result:
                imported_count += 1

        print("Imported Products:", imported_count)

    except FileNotFoundError:
        print("JSON File Not Found!")

    except json.JSONDecodeError:
        print("JSON File Is Invalid!")

    except KeyError:
        print("Product Data Is Incomplete!")


if __name__ == "__main__":
    create_table()
