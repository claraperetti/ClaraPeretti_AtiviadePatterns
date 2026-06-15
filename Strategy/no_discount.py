from discount_strategy import DiscountStrategy


class NoDiscount(DiscountStrategy):

    def apply(self, subtotal):
        return subtotal