"""Menu-driven Stock Portfolio Performance Tracker."""

from task2_portfolio import (
    add_holding, load_holdings, build_report, save_snapshot
)


def ask_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")


def show_holdings():
    holdings = load_holdings()
    if not holdings:
        print("\nYour portfolio is empty.")
        return
    print("\n--- Your Holdings ---")
    for index, item in enumerate(holdings, start=1):
        print(
            f"{index}. {item['symbol']} | Quantity: {item['quantity']:g} "
            f"| Buy price: {item['buy_price']:.2f}"
        )


def view_performance():
    holdings = load_holdings()
    if not holdings:
        print("\nAdd at least one stock first.")
        return

    manual_prices = {}
    print("\nFetching latest available prices...")
    # First attempt is live. Ask for a manual price only when live data is unavailable.
    rows = []
    for holding in holdings:
        symbol = holding["symbol"]
        from task2_portfolio import get_live_price, calculate_position
        price = get_live_price(symbol)
        if price is None:
            print(f"Live price unavailable for {symbol}.")
            price = ask_float(f"Enter current price for {symbol}: ₹")
        rows.append(calculate_position(holding, price))

    print("\n--- Portfolio Performance ---")
    total_invested = 0.0
    total_value = 0.0
    for row in rows:
        total_invested += row["invested"]
        total_value += row["current_value"]
        print(
            f"\n{row['symbol']}: quantity={row['quantity']:g}, "
            f"buy={row['buy_price']:.2f}, current={row['current_price']:.2f}"
        )
        print(
            f"  Invested: ₹{row['invested']:.2f} | "
            f"Value: ₹{row['current_value']:.2f} | "
            f"P/L: ₹{row['profit_loss']:.2f}"
        )

    total_pl = total_value - total_invested
    print("\n--- Total ---")
    print(f"Investment: ₹{total_invested:.2f}")
    print(f"Current value: ₹{total_value:.2f}")
    print(f"Total profit/loss: ₹{total_pl:.2f}")
    save_snapshot(rows)
    print("Snapshot saved to portfolio_history.csv.")


def main():
    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Add stock")
        print("2. View holdings")
        print("3. Calculate portfolio performance")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            symbol = input("Enter stock symbol (example: TCS.NS): ")
            quantity = ask_float("Enter quantity: ")
            buy_price = ask_float("Enter buying price per share: ₹")
            try:
                add_holding(symbol, quantity, buy_price)
                print("Stock added successfully.")
            except ValueError as error:
                print(f"Could not add stock: {error}")
        elif choice == "2":
            show_holdings()
        elif choice == "3":
            view_performance()
        elif choice == "4":
            print("Thank you for using the tracker.")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
