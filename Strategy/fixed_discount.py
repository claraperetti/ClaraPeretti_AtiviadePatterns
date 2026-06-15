from discount_strategy import DiscountStrategy


class FixedDiscount(DiscountStrategy):

    def __init__(self, amount):
        self.amount = amount

    def apply(self, subtotal):
        return max(0, subtotal - self.amount)