"""
Product Manager
---------------
product_manager.py
Handles adding, updating, removing, and listing products.
"""

# from product import Product
# from exceptions import DuplicateProductError, ProductNotFoundError

class ProductManager:
    def __init__(self):
        # Hint: Store products in a dictionary {id: Product}
        pass

    def add_product(self, product):
        """
        Add a new product to the system.
        Hint: Check if product ID already exists → raise DuplicateProductError.
        """
        pass

    def update_product(self, product_id, name=None, price=None, category=None):
        """
        Update product details by ID.
        Hint: Check if product exists before updating.
        """
        pass

    def remove_product(self, product_id):
        """
        Remove a product by ID.
        Hint: Raise ProductNotFoundError if not present.
        """
        pass

    def list_products(self):
        """
        Print all products in the system.
        """
        pass
