from order import Order


class Bill:
    """Calculates taxes, discounts, and final bill amount"""

    def __init__(self, order):
        self.order = order

    def get_subtotal(self):
        return self.order.calculate_total()

    def calculate_tax(self):
        return round(self.get_subtotal() * 0.05, 2)

    def apply_discount(self):
        subtotal = self.get_subtotal()
        if subtotal > 500:
            return round(subtotal * 0.10, 2)
        return 0

    def calculate_final_amount(self):
        subtotal = self.get_subtotal()
        tax = self.calculate_tax()
        discount = self.apply_discount()
        return round(subtotal + tax - discount, 2)

    def display_bill(self):
        subtotal = self.get_subtotal()
        tax = self.calculate_tax()
        discount = self.apply_discount()
        final_amount = self.calculate_final_amount()

        print("\n------ BILL ------")
        for item in self.order.order_items:
            print(f"{item.name} - ₹{item.price:.2f}")
        print("------------------")
        print(f"Subtotal    : ₹{subtotal:.2f}")
        print(f"Discount    : -₹{discount:.2f}")
        print(f"Tax (5%)    : +₹{tax:.2f}")
        print(f"Total Amount: ₹{final_amount:.2f}")