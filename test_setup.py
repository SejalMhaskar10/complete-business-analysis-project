# test_setup.py
import os
import pandas as pd

print("="*50)
print("TESTING PROJECT SETUP")
print("="*50)

# Get paths
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

print(f"\nScript location: {script_dir}")
print(f"Project root: {project_root}")

# Check for data files
data_dir = os.path.join(project_root, 'data')
print(f"\nChecking data folder: {data_dir}")

if os.path.exists(data_dir):
    csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    print(f"Found CSV files: {csv_files}")
    
    for file in csv_files:
        filepath = os.path.join(data_dir, file)
        df = pd.read_csv(filepath)
        print(f"  ✓ {file}: {len(df)} rows, {len(df.columns)} columns")
else:
    print("✗ Data folder not found!")
    print(f"Expected at: {data_dir}")

print("\n" + "="*50)
print("Setup test complete!")
print("="*50)
print("\nTo run the full project:")
print("  python data_cleaning.py")