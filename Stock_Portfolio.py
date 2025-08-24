import csv

# stock prices dictionary
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOGL": 140,  # Alphabet
    "MSFT": 320,   # Microsoft
    "AMZN": 130    # Amazon
}

def portfolio_tracker():
    portfolio = {}
    total_value = 0

    print("📈 Welcome to Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Enter 'done' when you are finished.\n")

    while True:
        stock = input("Enter stock symbol: ").upper()
        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("❌ Stock not available. Try again.")
            continue
        
        try:
            qty = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("⚠️ Please enter a valid number.")
            continue
        if stock in portfolio:
            portfolio[stock] += qty
        else:
            portfolio[stock] = qty

    # Calculate total investment
    print("\n--- Portfolio Summary ---")
    for stock, qty in portfolio.items():
        value = qty * stock_prices[stock]
        total_value += value
        print(f"{stock} - {qty} shares × ${stock_prices[stock]} = ${value}")

    print(f"\n💰 Total Investment Value: ${total_value}")
    # Save results
    choice = input("\nDo you want to save this result? (txt/csv/no): ").lower()

    if choice == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("-----------------------\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
            f.write(f"\nTotal Investment Value: ${total_value}")
        print("✅ Saved as portfolio.txt")

    elif choice == "csv":
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock], qty * stock_prices[stock]])
            writer.writerow([])
            writer.writerow(["Total", "", "", total_value])
        print("✅ Saved as portfolio.csv")

    else:
        print("❌ Not saved. Exiting program.")

portfolio_tracker()
