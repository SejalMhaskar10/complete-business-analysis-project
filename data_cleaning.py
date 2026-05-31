# notebooks/data_cleaning.py
import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

def main():
    print("="*60)
    print("DATA CLEANING PROCESS STARTED")
    print("="*60)
    
    # Get the project root (parent directory of notebooks folder)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    # Set file paths - CSV files are in the 'data' folder at project root
    churn_file = os.path.join(project_root, 'data', 'customer_churn.csv')
    sales_file = os.path.join(project_root, 'data', 'sales_data.csv')
    
    # Check if files exist
    if not os.path.exists(churn_file):
        print(f"ERROR: Cannot find {churn_file}")
        print(f"Looking in: {churn_file}")
        return
    
    if not os.path.exists(sales_file):
        print(f"ERROR: Cannot find {sales_file}")
        return
    
    print(f"✓ Found churn data: {churn_file}")
    print(f"✓ Found sales data: {sales_file}")
    
    # ============================================
    # 1. LOAD AND CLEAN CUSTOMER CHURN DATA
    # ============================================
    
    churn_df = pd.read_csv(churn_file)
    print(f"\nChurn data shape: {churn_df.shape}")
    print(f"Churn rate: {churn_df['Churn'].mean()*100:.2f}%")
    
    # Create derived features
    churn_df['Tenure_Group'] = pd.cut(churn_df['Tenure'], 
                                       bins=[0, 12, 24, 48, 72], 
                                       labels=['<1 year', '1-2 years', '2-4 years', '4+ years'])
    
    churn_df['Monthly_Charges_Group'] = pd.cut(churn_df['MonthlyCharges'],
                                                bins=[0, 50, 100, 150, 200],
                                                labels=['Low (<$50)', 'Medium ($50-100)', 
                                                        'High ($100-150)', 'Very High ($150+)'])
    
    # ============================================
    # 2. LOAD AND CLEAN SALES DATA
    # ============================================
    
    sales_df = pd.read_csv(sales_file)
    print(f"Sales data shape: {sales_df.shape}")
    
    # Convert Date to datetime
    sales_df['Date'] = pd.to_datetime(sales_df['Date'])
    sales_df['Month'] = sales_df['Date'].dt.month
    sales_df['Day'] = sales_df['Date'].dt.day
    sales_df['Weekday'] = sales_df['Date'].dt.day_name()
    
    # Verify Total_Sales = Quantity * Price
    sales_df['Calculated_Sales'] = sales_df['Quantity'] * sales_df['Price']
    sales_df['Total_Sales'] = sales_df['Calculated_Sales']
    sales_df = sales_df.drop('Calculated_Sales', axis=1)
    
    # ============================================
    # 3. MERGE DATASETS
    # ============================================
    
    def extract_customer_number(cust_id):
        return int(''.join(filter(str.isdigit, str(cust_id))))
    
    churn_df['Cust_Num'] = churn_df['CustomerID'].apply(extract_customer_number)
    sales_df['Cust_Num'] = sales_df['Customer_ID'].apply(extract_customer_number)
    
    merged_df = sales_df.merge(churn_df, on='Cust_Num', how='left')
    print(f"Merged data shape: {merged_df.shape}")
    
    # ============================================
    # 4. SAVE CLEANED DATA
    # ============================================
    
    # Create output directory in project root
    output_dir = os.path.join(project_root, 'cleaned_data')
    os.makedirs(output_dir, exist_ok=True)
    
    churn_df.to_csv(os.path.join(output_dir, 'cleaned_churn_data.csv'), index=False)
    sales_df.to_csv(os.path.join(output_dir, 'cleaned_sales_data.csv'), index=False)
    merged_df.to_csv(os.path.join(output_dir, 'merged_sales_churn.csv'), index=False)
    
    print("\n" + "="*60)
    print("DATA CLEANING COMPLETE")
    print("="*60)
    print(f"Output saved to: {output_dir}")
    print(f"  - cleaned_churn_data.csv")
    print(f"  - cleaned_sales_data.csv")
    print(f"  - merged_sales_churn.csv")

if __name__ == "__main__":
    main()