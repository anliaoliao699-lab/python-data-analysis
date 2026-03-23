# analyzer.py
import pandas as pd
import numpy as np
from typing import Optional, Union

class SimpleDataAnalyser:
    def extract_property_info(self, file_path: str) -> pd.DataFrame:
        """
        Read property information from CSV file.
        
        Args:
            file_path (str): Path to the CSV file
            
        Returns:
            pd.DataFrame: Loaded property data
        """
        try:
            df = pd.read_csv(file_path)
            return df
        except Exception as e:
            print(f"Error loading file: {e}")
            return pd.DataFrame()
    
    def currency_exchange(self, dataframe: pd.DataFrame, exchange_rate: float) -> np.ndarray:
        """
        Convert property prices to target currency.
        
        Args:
            dataframe (pd.DataFrame): Property data
            exchange_rate (float): Currency exchange rate
            
        Returns:
            np.ndarray: Converted prices
        """
        try:
            prices = dataframe['price'].fillna(0).values
            return prices * exchange_rate
        except Exception as e:
            print(f"Error converting currency: {e}")
            return np.array([])

    def suburb_summary(self, dataframe: pd.DataFrame, suburb: str) -> None:
        """
        Display property summary statistics for a suburb.
        
        Args:
            dataframe (pd.DataFrame): Property data
            suburb (str): Target suburb or 'all'
        """
        try:
            if suburb.lower() == "all":
                df_filtered = dataframe
            else:
                df_filtered = dataframe[dataframe['suburb'].str.lower() == suburb.lower()]
                
            if len(df_filtered) == 0:
                print(f"No data found for suburb: {suburb}")
                return
                
            for feature in ['bedrooms', 'bathrooms', 'parking']:
                stats = df_filtered[feature].describe()
                print(f"\n{feature.capitalize()} Statistics:")
                print(f"Mean: {stats['mean']:.2f}")
                print(f"Std: {stats['std']:.2f}")
                print(f"Median: {stats['50%']:.2f}")
                print(f"Min: {stats['min']:.2f}")
                print(f"Max: {stats['max']:.2f}")
        except Exception as e:
            print(f"Error generating summary: {e}")

    def avg_land_size(self, dataframe: pd.DataFrame, suburb: str) -> Optional[float]:
        """
        Calculate average land size for a suburb.
        
        Args:
            dataframe (pd.DataFrame): Property data
            suburb (str): Target suburb or 'all'
            
        Returns:
            Optional[float]: Average land size in square meters
        """
        try:
            if suburb.lower() == "all":
                df_filtered = dataframe
            else:
                df_filtered = dataframe[dataframe['suburb'].str.lower() == suburb.lower()]
            
            if len(df_filtered) == 0:
                return None
                
            # Convert all land sizes to square meters and remove invalid values
            land_sizes = df_filtered['land_size'].replace(r'[^\d.]', '', regex=True).astype(float)
            return land_sizes.mean()
        except Exception as e:
            print(f"Error calculating average land size: {e}")
            return None

    def locate_price(self, target_price: float, data: pd.DataFrame, target_suburb: str) -> bool:
        """
        Search for a specific price in a suburb using recursive binary search.
        
        Args:
            target_price (float): Price to search for
            data (pd.DataFrame): Property data
            target_suburb (str): Target suburb
            
        Returns:
            bool: True if price is found, False otherwise
        """
        try:
            # Filter prices for target suburb
            suburb_prices = data[data['suburb'].str.lower() == target_suburb.lower()]['price'].dropna().values
            
            # Implement reverse insertion sort
            def reverse_insertion_sort(arr):
                for i in range(1, len(arr)):
                    key = arr[i]
                    j = i - 1
                    while j >= 0 and arr[j] < key:
                        arr[j + 1] = arr[j]
                        j -= 1
                    arr[j + 1] = key
                return arr
            
            # Sort prices in descending order
            sorted_prices = reverse_insertion_sort(suburb_prices.copy())
            
            # Implement recursive binary search
            def binary_search(arr, target, low, high):
                if high < low:
                    return False
                    
                mid = (low + high) // 2
                if abs(arr[mid] - target) < 0.01:  # Using small epsilon for float comparison
                    return True
                elif arr[mid] > target:
                    return binary_search(arr, target, mid + 1, high)
                else:
                    return binary_search(arr, target, low, mid - 1)
            
            return binary_search(sorted_prices, target_price, 0, len(sorted_prices) - 1)
        except Exception as e:
            print(f"Error searching for price: {e}")
            return False
