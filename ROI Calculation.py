# ROI Calculation
print("="*60)
print("IMPLEMENTATION ROI FORECAST")
print("="*60)

current_revenue = 10000000  # Example: $10M quarterly
current_churn_rate = 0.27  # 27% from data

# Expected improvements
churn_reduction_target = 0.15  # 15% reduction in churn
new_churn_rate = current_churn_rate * (1 - churn_reduction_target)

revenue_saved = current_revenue * (current_churn_rate - new_churn_rate)
implementation_cost = 250000  # Estimated $250k for program

roi = (revenue_saved - implementation_cost) / implementation_cost * 100

print(f"Current quarterly revenue: ${current_revenue:,.0f}")
print(f"Current churn rate: {current_churn_rate*100:.1f}%")
print(f"Target churn rate: {new_churn_rate*100:.1f}%")
print(f"Expected quarterly revenue saved: ${revenue_saved:,.0f}")
print(f"Implementation cost: ${implementation_cost:,.0f}")
print(f"Projected ROI: {roi:.0f}%")
print(f"Payback period: {implementation_cost / revenue_saved:.1f} quarters")