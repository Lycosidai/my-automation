import pandas as pd

file_path = 'restaurant_sales.xlsx'

# 讀取現有資料
df = pd.read_excel(file_path)

# 計算「每日總營業額」
# 邏輯：(現場營業額 + Uber + Foodpanda + Line Pay + 線上 + 全支付) - 店內臨時支出
# 備註：現場營業額(含儲) 已經包含了現金部分，所以加總所有支付管道後再扣除支出
cols_to_sum = ['現場營業額(含儲)', 'Uber', 'Foodpanda', 'Line Pay', '線上', '全支付']
df['每日總營業額'] = df[cols_to_sum].sum(axis=1) - df['店內臨時支出']

# 重新排序欄位，把「每日總營業額」放在「日期」後面方便查看
cols = list(df.columns)
cols.insert(1, cols.pop(cols.index('每日總營業額')))
df = df[cols]

# 儲存回 Excel
df.to_excel(file_path, index=False)
print(f"Updated {file_path} with '每日總營業額' column.")
