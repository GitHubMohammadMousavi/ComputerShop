import requests
from product import Product

##def get_product_data():
##    url = "https://jsonplaceholder.typicode.com/posts/1"
##
##    response = requests.get(url, timeout=10)
##    print("status code:", response.status_code)
##
##    data = response.json()
##    print("User ID:", data["userId"])
##    print("Post ID:", data["id"])
##    print("Title:", data["title"])
##    print("Body:", data["body"])
##    print(data)
##
##get_product_data()


##def get_all_post():
##    url = "https://jsonplaceholder.typicode.com/posts"
##
##    response = requests.get(url, timeout=10)
##
##    data = response.json()
##
##    for post in data[:10]:
##        print("Post ID", post["id"])
##        print("Title", post["title"])
##        print("--------------")
##
##get_all_post()



def get_products():
    url = "https://dummyjson.com/products?limit=10"

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    
    print("status code:", response.status_code)

    data = response.json()

    products = data["products"]
    product_object = []
    for item in products:
        new_product = Product(
            item["title"],
            item["price"],
            item["stock"]
            )
        product_object.append(new_product)
    return product_object
    
##    for product in product_object:
##        product.show_info()
            
##    for product in products:
##        print("Product Name:", product["title"])
##        print("Price", product["price"])
##        print("stock", product["stock"])
##        print("-------------------")

##get_products()

