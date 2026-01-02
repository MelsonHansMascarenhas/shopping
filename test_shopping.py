from shopping import calculate_total_bill, shopping_benefits

def test_calculate_total_bill():
    assert calculate_total_bill([100, 200, 300]) == 600
    assert calculate_total_bill([]) == 0
    assert calculate_total_bill([1000]) == 1000

def test_shopping_benefits():
    assert shopping_benefits(6000) == "Eligible for Premium Membership + 20% Discount"
    assert shopping_benefits(3500) == "Eligible for 10% Discount"
    assert shopping_benefits(1500) == "Eligible for Free Delivery"
    assert shopping_benefits(500) == "No Offers Available"