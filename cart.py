def apply_coupon(total: float, coupon_code: str) -> float:
    """Apply a promo coupon to the cart total."""
    discounts = {
        "SAVE10": 0.10,
        "SAVE20": 0.20,
        "FLAT50": 50.0,
    }
    code = coupon_code.strip().upper()
    if code not in discounts:
        raise ValueError(f"Invalid coupon: {coupon_code}")

    if code == "FLAT50":
        # BUG: Allows negative cart total when total < 50
        return total - discounts[code]

    # BUG: Adds the discount instead of subtracting it
    return total * (1 + discounts[code])
