import json
import os

# ------------------------------
# Product Class
# ------------------------------
class Product:
    product_id_counter = 1

    def __init__(self, name, price, category, stock):
        self.id = Product.product_id_counter
        Product.product_id_counter += 1
        self.name = name
        self.price = price
        self.category = category
        self.stock = stock

    def update_stock(self, amount):
        self.stock += amount

    def reduce_stock(self, amount):
        if amount <= self.stock:
            self.stock -= amount
            return True
        return False

    def __repr__(self):
        return f"{self.id}. {self.name} - Rs.{self.price} ({self.category}) | Stock: {self.stock}"


# ------------------------------
# Shopping Cart Class
# ------------------------------
class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, product, quantity):
        if product.stock < quantity:
            print("❌ Not enough stock!")
            return
        
        if product.id in self.items:
            self.items[product.id]['quantity'] += quantity
        else:
            self.items[product.id] = {
                "product": product,
                "quantity": quantity
            }

        product.reduce_stock(quantity)
        print(f"✔ Added {quantity} x {product.name} to cart.")

    def remove_from_cart(self, product_id):
        if product_id in self.items:
            product = self.items[product_id]["product"]
            qty = self.items[product_id]["quantity"]
            product.update_stock(qty)
            del self.items[product_id]
            print("✔ Item removed from cart.")
        else:
            print("❌ Item not found in cart!")

    def view_cart(self):
        if not self.items:
            print("🛒 Cart is empty.")
            return

        print("\n🛒 YOUR CART:")
        for item in self.items.values():
            p = item["product"]
            q = item["quantity"]
            print(f"{p.name} - Rs.{p.price} x {q} = Rs.{p.price * q}")

    def checkout(self):
        if not self.items:
            print("❌ Cart is empty!")
            return

        total = sum(item["product"].price * item["quantity"] for item in self.items.values())
        gst = total * 0.18
        grand_total = total + gst

        print("\n🧾 BILL SUMMARY")
        print("----------------------------")
        for item in self.items.values():
            p = item["product"]
            q = item["quantity"]
            print(f"{p.name} x {q} = Rs.{p.price * q}")

        print("----------------------------")
        print(f"Subtotal: Rs.{total}")
        print(f"GST (18%): Rs.{gst:.2f}")
        print(f"TOTAL: Rs.{grand_total:.2f}")
        print("----------------------------")

        self.items.clear()
        print("✔ Checkout complete. Thank you for shopping!")


# ------------------------------
# Store Class
# ------------------------------
class Store:
    def __init__(self):
        self.products = []

    def add_product(self, name, price, category, stock):
        new_product = Product(name, price, category, stock)
        self.products.append(new_product)
        print("✔ Product added successfully!")

    def remove_product(self, product_id):
        for p in self.products:
            if p.id == product_id:
                self.products.remove(p)
                print("✔ Product removed.")
                return
        print("❌ Product not found!")

    def show_products(self):
        if not self.products:
            print("No products in store.")
            return
        print("\n🛍 AVAILABLE PRODUCTS:")
        for p in self.products:
            print(p)

    def search_product(self, name):
        for p in self.products:
            if p.name.lower() == name.lower():
                print("\n🔍 Product Found:")
                print(p)
                return p
        print("❌ Not found")
        return None


# ------------------------------
# Customer Class
# ------------------------------
class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = ShoppingCart()


# ------------------------------
# Menu System
# ------------------------------
def main():
    store = Store()
    customer = Customer("Guest")

    # Pre-loaded products
    store.add_product("Phone", 15000, "Electronics", 10)
    store.add_product("Laptop", 60000, "Electronics", 5)
    store.add_product("Shoes", 2500, "Fashion", 20)

    while True:
        print("\n====== ONLINE STORE MENU ======")
        print("1. Show all products")
        print("2. Add product to store")
        print("3. Remove product from store")
        print("4. Search product")
        print("5. Add to cart")
        print("6. View cart")
        print("7. Remove item from cart")
        print("8. Checkout")
        print("9. Exit")
        print("===============================")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            store.show_products()

        elif choice == 2:
            name = input("Name: ")
            price = int(input("Price: "))
            category = input("Category: ")
            stock = int(input("Stock: "))
            store.add_product(name, price, category, stock)

        elif choice == 3:
            pid = int(input("Enter product ID: "))
            store.remove_product(pid)

        elif choice == 4:
            name = input("Enter name to search: ")
            store.search_product(name)

        elif choice == 5:
            pid = int(input("Enter product ID: "))
            quantity = int(input("Quantity: "))

            product = next((p for p in store.products if p.id == pid), None)
            if product:
                customer.cart.add_to_cart(product, quantity)
            else:
                print("❌ Product not found")

        elif choice == 6:
            customer.cart.view_cart()

        elif choice == 7:
            pid = int(input("Enter product ID: "))
            customer.cart.remove_from_cart(pid)

        elif choice == 8:
            customer.cart.checkout()

        elif choice == 9:
            print("Thank you! Exiting...")
            break

        else:
            print("❌ Invalid input!")


if __name__ == "__main__":
    main()
