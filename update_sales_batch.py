import pandas as pd
import os

file_path = 'restaurant_sales.xlsx'

all_data = [
    # 2/1
    {'日期': '2/1', '現場營業額(含儲)': 5086, '店內臨時支出': 0, '錢櫃應有總額': 15086, '錢櫃實際收入': 5086, '營業額實繳': 5086, 'Uber': 245, 'Foodpanda': 292, 'Line Pay': 4040, '線上': 150, '全支付': 0},
    # 2/2
    {'日期': '2/2', '現場營業額(含儲)': 4172, '店內臨時支出': 0, '錢櫃應有總額': 14172, '錢櫃實際收入': 4172, '營業額實繳': 4172, 'Uber': 0, 'Foodpanda': 0, 'Line Pay': 2566, '線上': 0, '全支付': 0},
    # 2/3
    {'日期': '2/3', '現場營業額(含儲)': 5711, '店內臨時支出': 0, '錢櫃應有總額': 15711, '錢櫃實際收入': 5711, '營業額實繳': 5711, 'Uber': 0, 'Foodpanda': 311, 'Line Pay': 3320, '線上': 560, '全支付': 470},
    # 2/4
    {'日期': '2/4', '現場營業額(含儲)': 4533, '店內臨時支出': 0, '錢櫃應有總額': 14533, '錢櫃實際收入': 4533, '營業額實繳': 4533, 'Uber': 995, 'Foodpanda': 311, 'Line Pay': 3205, '線上': 170, '全支付': 0},
    # 2/5
    {'日期': '2/5', '現場營業額(含儲)': 4509, '店內臨時支出': 2190, '錢櫃應有總額': 12319, '錢櫃實際收入': 2319, '營業額實繳': 2319, 'Uber': 0, 'Foodpanda': 0, 'Line Pay': 2256, '線上': 335, '全支付': 235},
    # 2/6
    {'日期': '2/6', '現場營業額(含儲)': 7913, '店內臨時支出': 0, '錢櫃應有總額': 17913, '錢櫃實際收入': 7913, '營業額實繳': 7913, 'Uber': 485, 'Foodpanda': 0, 'Line Pay': 2857, '線上': 0, '全支付': 0},
    # 2/7 (Previously added, re-adding to ensure full sequence)
    {'日期': '2/7', '現場營業額(含儲)': 4251, '店內臨時支出': 0, '錢櫃應有總額': 14251, '錢櫃實際收入': 4251, '營業額實繳': 4251, 'Uber': 350, 'Foodpanda': 414, 'Line Pay': 2900, '線上': 155, '全支付': 0}
]

df_final = pd.DataFrame(all_data)
# Sort by date just in case
df_final['sort_key'] = df_final['日期'].apply(lambda x: int(x.split('/')[1]))
df_final = df_final.sort_values('sort_key').drop(columns=['sort_key'])

df_final.to_excel(file_path, index=False)
print(f"Data for all dates saved to {file_path}")
