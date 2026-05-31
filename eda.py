# notebooks/run_full_eda.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("="*60)
print("GENERATING FULL EDA VISUALIZATIONS")
print("="*60)

# Get paths
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

# Load data
cleaned_dir = os.path.join(project_root, 'cleaned_data')
churn_df = pd.read_csv(os.path.join(cleaned_dir, 'cleaned_churn_data.csv'))
sales_df = pd.read_csv(os.path.join(cleaned_dir, 'cleaned_sales_data.csv'))

# Create reports folder
reports_dir = os.path.join(project_root, 'reports')
os.makedirs(reports_dir, exist_ok=True)

# Set style
plt.style.use('default')
sns.set_palette("Set2")

print(f"Loaded {len(churn_df)} customer records")
print(f"Loaded {len(sales_df)} sales records")
print(f"Saving to: {reports_dir}")

# ============================================
# 1. Churn Rate by Contract Type
# ============================================
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

contract_churn = churn_df.groupby('Contract')['Churn'].mean().sort_values(ascending=False)
colors = ['#ff6b6b' if x > 0.3 else '#4ecdc4' for x in contract_churn.values]
bars = axes[0].bar(contract_churn.index, contract_churn.values*100, color=colors)
axes[0].set_ylabel('Churn Rate (%)')
axes[0].set_title('Churn Rate by Contract Type', fontsize=14, fontweight='bold')
axes[0].axhline(y=churn_df['Churn'].mean()*100, color='red', linestyle='--', 
                label=f"Overall: {churn_df['Churn'].mean()*100:.1f}%")
axes[0].legend()

for bar, rate in zip(bars, contract_churn.values*100):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                f'{rate:.1f}%', ha='center', fontsize=11, fontweight='bold')

senior_churn = churn_df.groupby('SeniorCitizen')['Churn'].mean()
senior_labels = ['Non-Senior', 'Senior']
axes[1].bar(senior_labels, senior_churn.values*100, color=['#95e77e', '#ffa07a'])
axes[1].set_ylabel('Churn Rate (%)')
axes[1].set_title('Churn Rate by Senior Citizen Status', fontsize=14, fontweight='bold')

for i, rate in enumerate(senior_churn.values*100):
    axes[1].text(i, rate + 0.5, f'{rate:.1f}%', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'churn_by_contract_senior.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: churn_by_contract_senior.png")

# ============================================
# 2. Sales Trends Over Time
# ============================================
sales_df['Date'] = pd.to_datetime(sales_df['Date'])
daily_sales = sales_df.groupby('Date')['Total_Sales'].sum().reset_index()

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(daily_sales['Date'], daily_sales['Total_Sales']/1000000, 
        color='#2c3e50', linewidth=1.5, alpha=0.7)
ax.set_xlabel('Date')
ax.set_ylabel('Total Sales (Millions)')
ax.set_title('Daily Sales Revenue Trend', fontsize=14, fontweight='bold')

# Add trend line
x_numeric = np.arange(len(daily_sales))
z = np.polyfit(x_numeric, daily_sales['Total_Sales'], 1)
p = np.poly1d(z)
ax.plot(daily_sales['Date'], p(x_numeric)/1000000, 
        color='red', linestyle='--', label='Trend Line', linewidth=2)
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'sales_trend.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: sales_trend.png")

# ============================================
# 3. Product Performance Heatmap
# ============================================
product_region_pivot = sales_df.pivot_table(
    values='Total_Sales', 
    index='Product', 
    columns='Region', 
    aggfunc='sum'
)

fig, ax = plt.subplots(figsize=(12, 6))
sns.heatmap(product_region_pivot/1000000, annot=True, fmt='.1f', cmap='YlOrRd', 
            linewidths=0.5, ax=ax)
ax.set_title('Total Sales by Product and Region (Millions $)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'product_region_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: product_region_heatmap.png")

# ============================================
# 4. Churn Drivers - Box Plot
# ============================================
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

churn_0_tenure = churn_df[churn_df['Churn'] == 0]['Tenure']
churn_1_tenure = churn_df[churn_df['Churn'] == 1]['Tenure']

bp1 = axes[0].boxplot([churn_0_tenure, churn_1_tenure], labels=['Stayed', 'Churned'], 
                      patch_artist=True, showmeans=True)
bp1['boxes'][0].set_facecolor('#95e77e')
bp1['boxes'][1].set_facecolor('#ffa07a')
axes[0].set_ylabel('Tenure (Months)')
axes[0].set_title('Tenure Distribution by Churn Status', fontsize=12, fontweight='bold')
axes[0].grid(True, alpha=0.3)

churn_0_charges = churn_df[churn_df['Churn'] == 0]['MonthlyCharges']
churn_1_charges = churn_df[churn_df['Churn'] == 1]['MonthlyCharges']

bp2 = axes[1].boxplot([churn_0_charges, churn_1_charges], labels=['Stayed', 'Churned'],
                      patch_artist=True, showmeans=True)
bp2['boxes'][0].set_facecolor('#95e77e')
bp2['boxes'][1].set_facecolor('#ffa07a')
axes[1].set_ylabel('Monthly Charges ($)')
axes[1].set_title('Monthly Charges by Churn Status', fontsize=12, fontweight='bold')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'churn_drivers_boxplot.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: churn_drivers_boxplot.png")

# ============================================
# 5. Payment Method Analysis
# ============================================
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

payment_churn = churn_df.groupby('PaymentMethod')['Churn'].mean().sort_values(ascending=False)
colors_payment = ['#ff6b6b' if x > 0.25 else '#4ecdc4' for x in payment_churn.values]
bars = axes[0].bar(payment_churn.index, payment_churn.values*100, color=colors_payment)
axes[0].set_ylabel('Churn Rate (%)')
axes[0].set_title('Churn Rate by Payment Method', fontsize=12, fontweight='bold')
axes[0].tick_params(axis='x', rotation=45)

for bar, rate in zip(bars, payment_churn.values*100):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{rate:.1f}%', ha='center', fontsize=9)

paperless_churn = churn_df.groupby('PaperlessBilling')['Churn'].mean()
labels = ['Paperless: No', 'Paperless: Yes']
axes[1].bar(labels, paperless_churn.values*100, color=['#95e77e', '#ffa07a'])
axes[1].set_ylabel('Churn Rate (%)')
axes[1].set_title('Impact of Paperless Billing on Churn', fontsize=12, fontweight='bold')

for i, rate in enumerate(paperless_churn.values*100):
    axes[1].text(i, rate + 0.5, f'{rate:.1f}%', ha='center', fontsize=11)

plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'payment_churn_analysis.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: payment_churn_analysis.png")

# ============================================
# 6. Additional: Top Products by Revenue
# ============================================
fig, ax = plt.subplots(figsize=(10, 6))
product_revenue = sales_df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=True)
colors = plt.cm.viridis(np.linspace(0, 1, len(product_revenue)))
ax.barh(product_revenue.index, product_revenue.values/1000000, color=colors)
ax.set_xlabel('Total Revenue (Millions $)')
ax.set_title('Total Revenue by Product', fontsize=14, fontweight='bold')
for i, (product, revenue) in enumerate(product_revenue.items()):
    ax.text(revenue/1000000 + 0.5, i, f'${revenue/1000000:.1f}M', va='center')
plt.tight_layout()
plt.savefig(os.path.join(reports_dir, 'product_revenue.png'), dpi=150, bbox_inches='tight')
plt.close()
print("✓ Saved: product_revenue.png")

print("\n" + "="*60)
print("FULL EDA COMPLETE!")
print("="*60)
print(f"\nAll visualizations saved to: {reports_dir}")
print("\nGenerated files:")
for file in os.listdir(reports_dir):
    if file.endswith('.png'):
        print(f"  📊 {file}")
        