# notebooks/run_analysis_simple.py
import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import roc_auc_score

print("="*50)
print("RUNNING SIMPLE ANALYSIS")
print("="*50)

# Get project root
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

# Load data
cleaned_dir = os.path.join(project_root, 'cleaned_data')
churn_df = pd.read_csv(os.path.join(cleaned_dir, 'cleaned_churn_data.csv'))
sales_df = pd.read_csv(os.path.join(cleaned_dir, 'cleaned_sales_data.csv'))
merged_df = pd.read_csv(os.path.join(cleaned_dir, 'merged_sales_churn.csv'))

# Create reports folder
reports_dir = os.path.join(project_root, 'reports')
os.makedirs(reports_dir, exist_ok=True)

print(f"Loaded {len(churn_df)} customers")
print(f"Loaded {len(sales_df)} sales records")
print(f"Loaded {len(merged_df)} merged records")
print(f"Overall churn rate: {churn_df['Churn'].mean()*100:.2f}%")

# Simple analysis - Churn by contract
contract_churn = churn_df.groupby('Contract')['Churn'].mean()
print("\nChurn Rate by Contract Type:")
for contract, rate in contract_churn.items():
    print(f"  {contract}: {rate*100:.1f}%")

# Simple prediction model
print("\nBuilding prediction model...")
le = LabelEncoder()
churn_df['Contract_Encoded'] = le.fit_transform(churn_df['Contract'])

features = ['Tenure', 'MonthlyCharges', 'TotalCharges', 'Contract_Encoded']
X = churn_df[features]
y = churn_df['Churn']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred_proba = model.predict_proba(X_test)[:, 1]
auc_score = roc_auc_score(y_test, y_pred_proba)
print(f"Model AUC-ROC Score: {auc_score:.3f}")

# Feature importance
importance = pd.DataFrame({
    'Feature': features,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)
print("\nFeature Importance:")
for _, row in importance.iterrows():
    print(f"  {row['Feature']}: {row['Importance']*100:.1f}%")

# Save results
with open(os.path.join(reports_dir, 'analysis_summary.txt'), 'w') as f:
    f.write("BUSINESS ANALYSIS SUMMARY\n")
    f.write("="*40 + "\n\n")
    f.write(f"Total Customers: {len(churn_df)}\n")
    f.write(f"Churn Rate: {churn_df['Churn'].mean()*100:.2f}%\n\n")
    f.write("Churn by Contract:\n")
    for contract, rate in contract_churn.items():
        f.write(f"  {contract}: {rate*100:.1f}%\n")
    f.write(f"\nModel AUC-ROC: {auc_score:.3f}\n")
    f.write("\nTop Predictors:\n")
    for _, row in importance.iterrows():
        f.write(f"  {row['Feature']}: {row['Importance']*100:.1f}%\n")

print(f"\n✓ Results saved to: {os.path.join(reports_dir, 'analysis_summary.txt')}")

# Also save as CSV for easy viewing
contract_summary = pd.DataFrame({
    'Contract': contract_churn.index,
    'Churn_Rate_Percent': contract_churn.values * 100
})
contract_summary.to_csv(os.path.join(reports_dir, 'churn_by_contract.csv'), index=False)
print(f"✓ Saved: {os.path.join(reports_dir, 'churn_by_contract.csv')}")

print("\n" + "="*50)
print("ANALYSIS COMPLETE")
print("="*50)