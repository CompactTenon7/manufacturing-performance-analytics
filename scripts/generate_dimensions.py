import os
import pandas as pd

os.makedirs("data", exist_ok=True)

dim_line = pd.DataFrame({
    "line_id": [1, 2, 3, 4],
    "line_name": ["Line A", "Line B", "Line C", "Line D"],
    "rated_speed_units_per_hour": [1200, 1000, 800, 1500],
})

dim_shift = pd.DataFrame({
    "shift_id": [1, 2, 3],
    "shift_name": ["Morning", "Afternoon", "Night"],
    "start_hour": [6, 14, 22],
    "end_hour": [14, 22, 6],
})

dim_product = pd.DataFrame({
    "product_id": [1, 2, 3, 4, 5],
    "product_name": ["Product P1", "Product P2", "Product P3",
                     "Product P4", "Product P5"],
    "product_family": ["Family X", "Family X", "Family Y",
                       "Family Y", "Family Z"],
})

dim_downtime_reason = pd.DataFrame({
    "reason_id": [1, 2, 3, 4, 5, 6, 7],
    "reason": ["Mechanical breakdown", "Electrical fault",
               "Material shortage", "Blockage or jam",
               "Changeover", "Cleaning", "Planned maintenance"],
    "category": ["Unplanned", "Unplanned", "Unplanned", "Unplanned",
                 "Planned", "Planned", "Planned"],
})

tables = {
    "dim_line": dim_line,
    "dim_shift": dim_shift,
    "dim_product": dim_product,
    "dim_downtime_reason": dim_downtime_reason,
}

for name, table in tables.items():
    table.to_csv(f"data/{name}.csv", index=False)
    print(name, table.shape)