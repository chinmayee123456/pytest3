def product_details(name,pro_id,qty,price):
    result=(
        f"Product name:{name}\n"
        f"Product ID:{pro_id}\n"
        f"Quantity:{qty}\n"
        f"Price:{price}"
    )
    return result
if __name__ == "__main__":
    name="Kitkat"
    pro_id="k193"
    qty="40g"
    price=20
    print(product_details(name, pro_id, qty, price))