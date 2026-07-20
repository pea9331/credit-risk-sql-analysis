from project_utils import load_credit_data


df = load_credit_data()

print("数据行数和列数",df.shape)
print("customer_id重复数量",df["customer_id"].duplicated().sum())
print("全部字段缺失值总数",df.isna().sum().sum())
print("\ndefault_next_month分布:")
print(df["default_next_month"].value_counts().sort_index())

overall_default_rate=df["default_next_month"].mean()*100
print(f"\n总体违约率:{overall_default_rate:.2f}%")


