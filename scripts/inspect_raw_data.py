from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "default_of_credit_card_clients.xls"


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"找不到原始数据文件：{DATA_PATH}")

    # 原始Excel第1行是X1-X23、Y等代号，第2行才是真正字段名。
    df = pd.read_excel(DATA_PATH, sheet_name="Data", header=1)

    print("=== 1. 数据规模 ===")
    print(f"记录数：{df.shape[0]}")
    print(f"字段数：{df.shape[1]}")

    print("\n=== 2. 字段名称 ===")
    for column in df.columns:
        print(column)

    print("\n=== 3. 缺失值 ===")
    print(df.isna().sum().to_string())
    print(f"缺失值总数：{int(df.isna().sum().sum())}")

    print("\n=== 4. 重复检查 ===")
    print(f"完全重复记录数：{int(df.duplicated().sum())}")
    print(f"重复ID数：{int(df['ID'].duplicated().sum())}")

    categorical_columns = [
        "SEX",
        "EDUCATION",
        "MARRIAGE",
        "PAY_0",
        "PAY_2",
        "PAY_3",
        "PAY_4",
        "PAY_5",
        "PAY_6",
        "default payment next month",
    ]

    print("\n=== 5. 分类与编码字段取值 ===")
    for column in categorical_columns:
        values = sorted(df[column].dropna().unique().tolist())
        print(f"{column}: {values}")

    numeric_columns = [
        "LIMIT_BAL",
        "AGE",
        "BILL_AMT1",
        "BILL_AMT2",
        "BILL_AMT3",
        "BILL_AMT4",
        "BILL_AMT5",
        "BILL_AMT6",
        "PAY_AMT1",
        "PAY_AMT2",
        "PAY_AMT3",
        "PAY_AMT4",
        "PAY_AMT5",
        "PAY_AMT6",
    ]

    print("\n=== 6. 数值字段范围 ===")
    print(df[numeric_columns].agg(["min", "max"]).T.to_string())


if __name__ == "__main__":
    main()