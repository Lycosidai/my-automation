import pandas as pd
import os

file_path = 'restaurant_sales.xlsx'
new_data = {
    '日期': '2/7',
    '現場營業額(含儲)': 4251,
    '店內臨時支出': 0,
    '錢櫃應有總額': 14251,
    '錢櫃實際收入': 4251,
    '營業額實繳': 4251,
    'Uber': 350,
    'Foodpanda': 414,
    'Line Pay': 2900,
    '線上': 155,
    '全支付': 0
}

df_new = pd.DataFrame([new_data])

if os.path.exists(file_path):
    df_existing = pd.read_excel(file_path)
    df_final = pd.concat([df_existing, df_new], ignore_index=True)
else:
    df_final = df_new

df_final.to_excel(file_path, index=False)
print(f"Data saved to {file_path}")
