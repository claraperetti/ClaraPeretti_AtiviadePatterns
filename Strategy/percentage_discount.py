from discount_strategy import DiscountStrategy


class PercentageDiscount(DiscountStrategy):

    def __init__(self, percent):
        self.percent = percent

    def apply(self, subtotal):
        return subtotal * (1 - self.percent / 100)