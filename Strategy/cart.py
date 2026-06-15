class Cart:

    def __init__(self, subtotal, strategy):
        self.subtotal = subtotal
        self.strategy = strategy

    def set_discount_strategy(self, strategy):
        self.strategy = strategy

    def total(self):
        return self.strategy.apply(self.subtotal)