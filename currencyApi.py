import requests

# Function to get exchange rates for a given base currency
def get_rates(base_currency):
    """
    1) Build API URL using the base currency
    2) Call the API and raise for HTTP errors
    3) Parse JSON and return the 'rates' dict (or empty dict on failure)
    """
    key = "b8cda82aac21198d992ffabbf8ff80d45c2e"
    output = "json"
    url = f"https://currencyapi.net/api/v1/rates?key={key}&base={base_currency}&output={output}"
    headers = {'Accept': 'application/json'}
    try:
        resp = requests.get(url, headers=headers, timeout=10)  # network call
        resp.raise_for_status()  # raise for non-2xx responses
        data = resp.json()       # parse JSON
    except Exception as e:
        print("Error fetching rates:", e)
        return {}                # return empty dict on error

    # return the rates mapping (safe get)
    return data.get("rates", {})

# Function to print all available currencies
def list_currencies(rates):
    """
    Print all currency codes available in the rates mapping.
    """
    if not rates:
        print("No rates available to list.")
        return
    print("Available currencies:")
    for currency in sorted(rates.keys()):
        print(currency, end="  ")
    print("\n")

# Function to convert an amount from one currency to another
def convert_currency(amount, from_currency, to_currency):
    """
    1) Fetch rates where base == from_currency
    2) Look up to_currency rate and multiply amount
    """
    rates = get_rates(from_currency)      # Get rates for base currency
    if not rates:
        print("Could not fetch rates for", from_currency)
        return
    rate = rates.get(to_currency)         # Get rate for target currency
    if rate is None:
        print(f"Conversion rate for {to_currency} not found.")
        return
    converted = amount * rate             # Calculate converted amount
    print(f"{amount} {from_currency} = {converted:.6f} {to_currency}")

# Function to get and print the exchange rate between two currencies
def get_exchange_rate(from_currency, to_currency):
    """
    Fetch and print 1 from_currency in terms of to_currency.
    """
    rates = get_rates(from_currency)      # Get rates for base currency
    if not rates:
        print("Could not fetch rates for", from_currency)
        return
    rate = rates.get(to_currency)         # Get rate for target currency
    if rate is None:
        print(f"Exchange rate for {to_currency} not found.")
        return
    print(f"1 {from_currency} = {rate:.6f} {to_currency}")

# Main program loop
def main():
    while True:
        # Show menu options to the user
        print("\nChoose an option:")
        print("1. List available currencies")
        print("2. Convert from one currency to another")
        print("3. Convert from two different currencies to a third currency")
        print("4. Get exchange rate between two currencies")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            # Option 1: List all available currencies for a base currency
            base = input("Enter base currency (e.g., USD): ").upper().strip()
            rates = get_rates(base)
            list_currencies(rates)

        elif choice == "2":
            # Option 2: Convert from one currency to another
            from_currency = input("From currency (e.g., USD): ").upper().strip()
            to_currency = input("To currency (e.g., AED): ").upper().strip()
            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Invalid amount.")
                continue
            convert_currency(amount, from_currency, to_currency)

        elif choice == "3":
            # Option 3: Convert from two different currencies to a third currency
            from_currency1 = input("First currency (e.g., USD): ").upper().strip()
            try:
                amount1 = float(input(f"Enter amount in {from_currency1}: "))
            except ValueError:
                print("Invalid amount.")
                continue
            from_currency2 = input("Second currency (e.g., EUR): ").upper().strip()
            try:
                amount2 = float(input(f"Enter amount in {from_currency2}: "))
            except ValueError:
                print("Invalid amount.")
                continue
            to_currency = input("Convert both to (e.g., AED): ").upper().strip()
            # Get rates for both source currencies
            rates1 = get_rates(from_currency1)
            rates2 = get_rates(from_currency2)
            rate1 = rates1.get(to_currency)
            rate2 = rates2.get(to_currency)
            if rate1 is None or rate2 is None:
                print("Conversion rate for one or both currencies not found.")
                continue
            # Convert both amounts to target currency and sum
            total = amount1 * rate1 + amount2 * rate2
            print(f"{amount1} {from_currency1} + {amount2} {from_currency2} = {total:.6f} {to_currency}")

        elif choice == "4":
            # Option 4: Get exchange rate between two currencies
            from_currency = input("From currency (e.g., USD): ").upper().strip()
            to_currency = input("To currency (e.g., AED): ").upper().strip()
            get_exchange_rate(from_currency, to_currency)

        elif choice == "5":
            # Option 5: Exit the program
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()