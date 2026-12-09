from menu import Menu
from menu_item import MenuItem
from order import Order
from bill import Bill


class Restaurant:
    """This class controls the restaurant system"""

    def __init__(self):
        self.menu = Menu()
        self.order = Order()

    def load_menu(self):
        self.menu.add_item(MenuItem(1, "Burger", 120))
        self.menu.add_item(MenuItem(2, "Pizza", 250))
        self.menu.add_item(MenuItem(3, "Pasta", 180))
        self.menu.add_item(MenuItem(4, "Coffee", 80))

    def show_menu(self):
        self.menu.display_menu()

    def take_order(self):
        try:
            item_id = int(input("Enter item ID to order: "))
        except ValueError:
            print("Please enter a valid numeric item ID.")
            return

        item = self.menu.search_item(item_id)
        if item:
            self.order.add_item(item)
        else:
            print("Item not found in menu.")

    def view_current_order(self):
        self.order.view_order()

    def generate_customer_bill(self):
        if not self.order.order_items:
            print("Cannot generate bill for an empty order.")
            return
        bill = Bill(self.order)
        bill.display_bill()