from product import product_details
def test_product_details():
    expected_output=(
         "Product name=Kitkat\n"
         "Product ID=k193\n"
         "Quantity=40g\n"
         "Price=20\n"
    )
    assert product_details("Kitkat","k193","40g",20)==expected_output
   