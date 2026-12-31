class Product:
    def __init__(self, name, price, stock, product_id=None):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        print("Product ID:", self.id)
        print("Product Name:", self.name)
        print("Product Price:", self.price)
        print("Product Stock:", self.stock)
    
