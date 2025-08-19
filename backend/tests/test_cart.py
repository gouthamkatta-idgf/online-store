def cart_total(cart):
    return sum(item["price"] for item in cart)

def test_cart_total():
    cart = [{"item": "laptop", "price": 1000}, {"item": "mouse", "price": 50}]
    assert cart_total(cart) == 1050
