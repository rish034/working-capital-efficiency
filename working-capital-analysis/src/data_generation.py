import numpy as np
import pandas as pd

np.random.seed(42)  # for reproducibility

n = 500  # number of companies

# Revenue (in millions)
revenue = np.random.uniform(50, 500, n)

# COGS (50–70% of revenue)
cogs = revenue * np.random.uniform(0.5, 0.7, n)

# Accounts Receivable (10–30% of revenue)
accounts_receivable = revenue * np.random.uniform(0.1, 0.3, n)

# Inventory (15–35% of COGS)
inventory = cogs * np.random.uniform(0.15, 0.35, n)

# Accounts Payable (10–25% of COGS)
accounts_payable = cogs * np.random.uniform(0.1, 0.25, n)

# Operating Expenses (20–40% of revenue)
operating_expenses = revenue * np.random.uniform(0.2, 0.4, n)

# Sales Growth (-5% to +20%)
sales_growth = np.random.uniform(-0.05, 0.2, n)

# Create DataFrame
df = pd.DataFrame({
    'Revenue': revenue,
    'COGS': cogs,
    'Accounts_Receivable': accounts_receivable,
    'Inventory': inventory,
    'Accounts_Payable': accounts_payable,
    'Operating_Expenses': operating_expenses,
    'Sales_Growth': sales_growth
})

df.head()