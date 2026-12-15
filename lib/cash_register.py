class CashRegister:
    """
    A model representing an e-commerce cash register that tracks items,
    calculates totals, applies percentage discounts, and voids transactions.
    """

    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Getter for the discount percentage."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """
        Validates that discount is an integer between 0 and 100 inclusive.
        Prints an error message if validation fails.
        """
        if type(value) is int and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """
        Adds an item (or multiple quantities of an item) to the register,
        updates the running total, and logs the transaction.
        """
        line_total = price * quantity
        self.total += line_total

        for _ in range(quantity):
            self.items.append(item)

        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        """
        Applies the current discount percentage to the total price.
        Note: Follows lab specification to also pop the last transaction
        and adjust items/price if transactions exist.
        """
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        discount_amount = self.total * (self.discount / 100)
        self.total -= discount_amount

    def void_last_transaction(self):
        """
        Reverses the most recent transaction by removing it from history,
        deducting its cost from the total, and removing its items from the list.
        """
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_tx = self.previous_transactions.pop()
        tx_total = last_tx["price"] * last_tx["quantity"]

        self.total -= tx_total

        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])