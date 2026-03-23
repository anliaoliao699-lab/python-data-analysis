class Investor:
    def __init__(self, analyzer, visualizer):
        self.analyzer = analyzer
        self.visualizer = visualizer
        self.data = None

    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\nProperty Investment Management System")
        print("1. Load Property Data")
        print("2. Convert Currency")
        print("3. View Suburb Summary")
        print("4. Calculate Average Land Size")
        print("5. View Property Value Distribution")
        print("6. View Sales Trend")
        print("7. Search for Property Price")
        print("8. Exit")

    def run(self) -> None:
        """Main program loop."""
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-8): ")
            
            if choice == "1":
                file_path = input("Enter the path to the property data file: ")
                self.data = self.analyzer.extract_property_info(file_path)
                if not self.data.empty:
                    print("Data loaded successfully!")
            
            elif choice == "2":
                if self.check_data():
                    try:
                        rate = float(input("Enter exchange rate: "))
                        converted = self.analyzer.currency_exchange(self.data, rate)
                        print("Conversion completed!")
                    except ValueError:
                        print("Please enter a valid exchange rate")
            
            elif choice == "3":
                if self.check_data():
                    suburb = input("Enter suburb name (or 'all' for all suburbs): ")
                    self.analyzer.suburb_summary(self.data, suburb)
            
            elif choice == "4":
                if self.check_data():
                    suburb = input("Enter suburb name (or 'all' for all suburbs): ")
                    avg_size = self.analyzer.avg_land_size(self.data, suburb)
                    if avg_size:
                        print(f"Average land size: {avg_size:.2f} m²")
            
            elif choice == "5":
                if self.check_data():
                    suburb = input("Enter suburb name (or 'all' for all suburbs): ")
                    currency = input("Enter target currency (default: AUD): ") or "AUD"
                    self.visualizer.prop_val_distribution(self.data, suburb, currency)
            
            elif choice == "6":
                if self.check_data():
                    self.visualizer.sales_trend(self.data)
            
            elif choice == "7":
                if self.check_data():
                    try:
                        price = float(input("Enter target price: "))
                        suburb = input("Enter suburb: ")
                        found = self.analyzer.locate_price(price, self.data, suburb)
                        print(f"Price {'found' if found else 'not found'} in {suburb}")
                    except ValueError:
                        print("Please enter a valid price")
            
            elif choice == "8":
                print("Thank you for using the Property Investment Management System!")
                break
            
            else:
                print("Invalid choice. Please try again.")

    def check_data(self) -> bool:
        """Check if data is loaded."""
        if self.data is None or self.data.empty:
            print("Please load property data first (Option 1)")
            return False
        return True