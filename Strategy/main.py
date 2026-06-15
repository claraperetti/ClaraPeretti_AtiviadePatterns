from cart import Cart
from no_discount import NoDiscount
from percentage_discount import PercentageDiscount
from fixed_discount import FixedDiscount


cart = Cart(200, NoDiscount())

print(f"Total (sem desconto): {cart.total()}")

cart.set_discount_strategy(PercentageDiscount(10))
print(f"Total (10%): {cart.total()}")

cart.set_discount_strategy(FixedDiscount(20))
print(f"Total (-20): {cart.total()}")