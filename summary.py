"""Order summary."""

def make_summary(cart, total):
    return f"{sum(cart.values())} items, total {total}"