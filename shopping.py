import sys

def calculate_total_bill(prices):
    if len(prices) == 0:
        return 0
    return sum(prices)

def shopping_benefits(total_bill):
    if total_bill >= 5000:
        return "Eligible for Premium Membership + 20% Discount"
    elif total_bill >= 3000:
        return "Eligible for 10% Discount"
    elif total_bill >= 1000:
        return "Eligible for Free Delivery"
    else:
        return "No Offers Available"

if __name__ == "__main__":

    script_name = sys.argv[0]

    if len(sys.argv) > 3:
        customer_name = sys.argv[1]
        city = sys.argv[2]
        prices = list(map(int, sys.argv[3:]))
        print("User provided shopping details:")
    else:
        customer_name = "Melson Hans Mascarenhas"
        city = "Mumbai"
        prices = [1200, 850, 640, 1500]
        print("No input given - using default values:")

    total_items = len(prices)
    total_bill = calculate_total_bill(prices)
    benefit = shopping_benefits(total_bill)

    print("\n========== Shopping Bill Summary ==========")
    print("Script Name:", script_name)
    print("Customer Name:", customer_name)
    print("City:", city)
    print("Item Prices:", prices)
    print("Total Items:", total_items)
    print("Total Bill Amount:", total_bill)
    print("Highest Item Price:", max(prices))
    print("Lowest Item Price:", min(prices))
    print("Shopping Benefits:", benefit)