# Sales Analysis System (Python + SQL)

# Aa program sales data SQLite database ma store kare che
# ane Python + SQL use kari analysis kare che

import sqlite3

# Database connect
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Sales table create karvu
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    quantity INTEGER,
    price REAL
)
""")
conn.commit()


# Sales record add karva mate

def add_sale():
    product = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    cursor.execute(
        "INSERT INTO sales (product_name, quantity, price) VALUES (?, ?, ?)",
        (product, qty, price)
    )
    conn.commit()
    print("Sales record Added Successfully !")


# Badha sales records dekhadva mate

def view_sales():
    cursor.execute("SELECT * FROM sales")
    records = cursor.fetchall()

    if records:
        print("\n--- Sales Records ---")
        for row in records:
            print(f"ID:{row[0]} | Product:{row[1]} | Qty:{row[2]} | Price:{row[3]}")
    else:
        print("There is no Sales record")


# Total sales calculate karva mate

def total_sales():
    cursor.execute("SELECT SUM(quantity * price) FROM sales")
    total = cursor.fetchone()[0]

    if total:
        print("Total Sales Amount:", total)
    else:
        print("No Sales data found")


# Product-wise sales summary

def product_wise_sales():
    cursor.execute("""
    SELECT product_name, SUM(quantity * price)
    FROM sales
    GROUP BY product_name
    """)
    records = cursor.fetchall()

    if records:
        print("\n--- Product-wise Sales ---")
        for row in records:
            print(f"Product: {row[0]} | Total Sales: {row[1]}")
    else:
        print("No Data available")


# Highest selling product

def highest_selling_product():
    cursor.execute("""
    SELECT product_name, SUM(quantity * price) as total
    FROM sales
    GROUP BY product_name
    ORDER BY total DESC
    LIMIT 1
    """)
    record = cursor.fetchone()

    if record:
        print(f"Highest Selling Product: {record[0]} | Sales: {record[1]}")
    else:
        print("No Sales data found")


# Main menu

def menu():
    while True:
        print("\n====== Sales Analysis System ======")
        print("1. Add Sale")
        print("2. View Sales")
        print("3. Total Sales")
        print("4. Product-wise Sales")
        print("5. Highest Selling Product")
        print("6. Exit")

        choice = input("Enter your Choice: ")

        if choice == "1":
            add_sale()
        elif choice == "2":
            view_sales()
        elif choice == "3":
            total_sales()
        elif choice == "4":
            product_wise_sales()
        elif choice == "5":
            highest_selling_product()
        elif choice == "6":
            print("The Program has Stopped.")
            break
        else:
            print("Invalid choice")


# Program start
menu()

# Database close
conn.close()
