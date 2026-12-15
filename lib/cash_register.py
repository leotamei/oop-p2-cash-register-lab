class CashRegister:
    """
    A model representing an e-commerce cash register that tracks items,
    calculates totals, applies percentage discounts, and voids transactions.
    """

    def __init__(self, discount=0):
        # Initialize private attribute and validate via the discount setter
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

        # Add the item name to the items list for each unit purchased
        for _ in range(quantity):
            self.items.append(item)

        # Record transaction details as a dictionary for future voiding/auditing
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        """
        Applies the current discount percentage to the total if a discount is set.
        Prints a warning if discount is 0, or prints the updated total after applying.
        """
        if self.discount == 0:
            print("There is no discount to apply.")
            return

        self.total = self.total - (self.total * (self.discount / 100))
        formatted_total = int(self.total) if isinstance(self.total, float) and self.total.is_integer() else self.total
        print(f"After the discount, the total comes to ${formatted_total}.")

    def void_last_transaction(self):
        """
        Reverses the most recent transaction by removing it from history,
        deducting its cost from the total, and removing its items from the list.
        """
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        # Remove and retrieve the most recent transaction
        last_tx = self.previous_transactions.pop()
        tx_total = last_tx["price"] * last_tx["quantity"]

        # Subtract the voided transaction amount from the running total
        self.total -= tx_total

        # Remove the corresponding quantity of the item from the items list
        for _ in range(last_tx["quantity"]):
            if last_tx["item"] in self.items:
                self.items.remove(last_tx["item"])