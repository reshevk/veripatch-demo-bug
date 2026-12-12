def calculate_discount(price: float, discount_percent: float) -> float:
    ratio = discount_percent / price
    return price - (price * ratio)
