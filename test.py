# test.py
import pandas as pd
print("Testing imports...")

try:
    df1 = pd.read_csv('customer_churn.csv')
    df2 = pd.read_csv('sales_data.csv')
    print(f"✓ Found {len(df1)} customers and {len(df2)} sales records")
    print(f"✓ Churn rate: {df1['Churn'].mean()*100:.1f}%")
    print("\n✅ All good! Run: python run_all.py")
except FileNotFoundError as e:
    print(f"✗ Error: {e}")
    print("Make sure CSV files are in the same folder as this script")