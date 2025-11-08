# Sales Dashboard (Excel + Python)

This project analyzes sales data using Excel pivot tables and Python.

## Files
- `sales_data.xlsx` — dataset
- `sales_dashboard_analysis.py` — analysis script
- `sales_summary.xlsx` — generated pivot summary

## How to Run
1. Install pandas (if needed):
```
pip install pandas
```
2. Run the script:
```
python sales_dashboard_analysis.py
```

## Excel Dashboard
1. Open `sales_data.xlsx` in Excel
2. Insert Pivot Table:
   - Rows: `region`
   - Columns: `category`
   - Values: `sales` (Sum)
3. Insert charts for visualization
