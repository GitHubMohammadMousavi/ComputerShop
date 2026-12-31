import requests

from product import Product
from database import (
    create_table,
    add_product,
    get_products,
    search_product,
    update_product,
    delete_product
)
from api_client import get_products as get_api_products


# Create database table
create_table()


while True:
    print("\n==== Computer Shop ====")
    print("1. Add Product")
    print("2. Show Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Remove Product")
    print("6. Import Products From API")
    print("7. Exit")

    choice = input("Select Option: ")

    # Add Product
    if choice == "1":
        name = input("Product Name: ")

        if not name.strip():
            print("Product Name Cannot Be Empty!")
            continue

        try:
            price = float(input("Enter Product Price: "))
            stock = int(input("Enter Product Stock: "))

            if price > 0 and stock >= 0:
                result = add_product(name, price, stock)

                if result:
                    print("Product Added Successfully!")
                else:
                    print("Product Already Exists!")

            else:
                print("Invalid Price or Stock!")

        except ValueError:
            print("Please Enter Valid Numbers!")

    # Show Products
    elif choice == "2":
        products = get_products()

        if not products:
            print("No Products Found!")
        else:
            for product in products:
                product.show_info()
                print("------------")

    # Search Product
    elif choice == "3":
        try:
            product_id = int(input("Enter Product ID: "))
            product = search_product(product_id)

            if product:
                product.show_info()
            else:
                print("Product Not Found!")

        except ValueError:
            print("Please Enter a Valid ID!")

    # Update Product
    elif choice == "4":
        try:
            product_id = int(input("Enter Product ID: "))
            product = search_product(product_id)

            if product:
                product.show_info()

                new_price = float(input("Enter New Price: "))
                new_stock = int(input("Enter New Stock: "))

                if new_price > 0 and new_stock >= 0:
                    result = update_product(
                        product_id,
                        new_price,
                        new_stock
                    )

                    if result:
                        print("Product Updated Successfully!")
                    else:
                        print("Product Update Failed!")

                else:
                    print("Invalid Price or Stock!")

            else:
                print("Product Not Found!")

        except ValueError:
            print("Please Enter Valid Numbers!")

    # Remove Product
    elif choice == "5":
        try:
            product_id = int(input("Enter Product ID: "))

            product = search_product(product_id)

            if product:
                product.show_info()

                confirm = input(
                    "Are You Sure You Want to Delete? (y/n): "
                )

                if confirm.lower() == "y":
                    result = delete_product(product_id)

                    if result:
                        print("Product Removed Successfully!")
                    else:
                        print("Product Removal Failed!")
                else:
                    print("Delete Cancelled!")

            else:
                print("Product Not Found!")

        except ValueError:
            print("Please Enter a Valid ID!")

    # Import Products From API
    elif choice == "6":
        try:
            api_products = get_api_products()

            print("Products received from API:", len(api_products))

            added_count = 0
            duplicate_count = 0

            for api_product in api_products:
                result = add_product(
                    api_product.name,
                    api_product.price,
                    api_product.stock
                )

                if result:
                    added_count += 1
                else:
                    duplicate_count += 1

            print("New Products Added:", added_count)
            print("Duplicate Products Skipped:", duplicate_count)

        except requests.exceptions.Timeout:
            print("Connection Timed Out!")

        except requests.exceptions.ConnectionError:
            print("Internet Connection Failed!")

        except requests.exceptions.HTTPError as e:
            print("API Server Error:", e)

        except ValueError as e:
            print("Invalid API Data:", e)

        except Exception as e:
            print("Error:", e)

    # Exit
    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid Option!")
