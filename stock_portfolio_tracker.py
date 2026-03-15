# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "AMZN": 3300
}

total_investment = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (AAPL, TSLA, GOOG, AMZN) or type 'done' to finish: ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        value = stock_prices[stock] * quantity
        total_investment += value
        print("Added value:", value)
    else:
        print("Stock not found in price list.")

print("\nTotal Investment Value:", total_investment)

# Optional: Save result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value: " + str(total_investment))
file.close()

print("Result saved to portfolio.txt")