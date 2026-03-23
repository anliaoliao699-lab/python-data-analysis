import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict

class DataVisualiser:
    def __init__(self):
        self.currency_dict: Dict[str, float] = {
            "AUD": 1,
            "USD": 0.66,
            "INR": 54.25,
            "CNY": 4.72,
            "JPY": 93.87,
            "HKD": 5.12,
            "KRW": 860.92,
            "GBP": 0.51,
            "EUR": 0.60,
            "SGD": 0.88
        }

    def prop_val_distribution(self, dataframe: pd.DataFrame, suburb: str, target_currency: str = "AUD") -> None:
        """
        Create and save histogram of property values.
        
        Args:
            dataframe (pd.DataFrame): Property data
            suburb (str): Target suburb or 'all'
            target_currency (str): Target currency for conversion
        """
        try:
            # Get exchange rate
            exchange_rate = self.currency_dict.get(target_currency.upper(), 1)
            if target_currency.upper() not in self.currency_dict:
                print(f"Warning: Currency {target_currency} not found. Using AUD.")
                target_currency = "AUD"
            
            # Filter data
            if suburb.lower() == "all":
                df_filtered = dataframe
            else:
                df_filtered = dataframe[dataframe['suburb'].str.lower() == suburb.lower()]
                if len(df_filtered) == 0:
                    print(f"No data found for suburb {suburb}. Using all suburbs.")
                    df_filtered = dataframe
            
            # Convert prices and create histogram
            prices = df_filtered['price'].dropna() * exchange_rate
            
            plt.figure(figsize=(10, 6))
            plt.hist(prices, bins=50, edgecolor='black')
            plt.title(f'Property Value Distribution ({target_currency})')
            plt.xlabel(f'Price ({target_currency})')
            plt.ylabel('Frequency')
            
            # Save plot
            filename = f'property_distribution_{suburb.lower()}_{target_currency.lower()}.png'
            plt.savefig(filename)
            plt.close()
            
            print(f"Histogram saved as {filename}")
        except Exception as e:
            print(f"Error creating property value distribution: {e}")

    def sales_trend(self, dataframe: pd.DataFrame) -> None:
        """
        Create and save line chart of sales trends.
        
        Args:
            dataframe (pd.DataFrame): Property data
        """
        try:
            # Extract year from date and count sales
            sales_by_year = dataframe['date'].dt.year.value_counts().sort_index()
            
            plt.figure(figsize=(12, 6))
            plt.plot(sales_by_year.index, sales_by_year.values, marker='o')
            plt.title('Property Sales Trend by Year')
            plt.xlabel('Year')
            plt.ylabel('Number of Properties Sold')
            plt.grid(True)
            
            # Save plot
            filename = 'sales_trend.png'
            plt.savefig(filename)
            plt.close()
            
            print(f"Sales trend plot saved as {filename}")
        except Exception as e:
            print(f"Error creating sales trend: {e}")
