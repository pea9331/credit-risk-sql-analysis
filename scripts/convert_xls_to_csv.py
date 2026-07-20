from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "default_of_credit_card_clients.xls"
)
OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "interim"
    / "credit_card_clients.csv"
)

COLUMN_MAPPING = {
    "ID": "customer_id",
    "LIMIT_BAL": "credit_limit",
    "SEX": "sex_code",
    "EDUCATION": "education_code",
    "MARRIAGE": "marriage_code",
    "AGE": "age",
    "PAY_0": "repayment_status_sep",
    "PAY_2": "repayment_status_aug",
    "PAY_3": "repayment_status_jul",
    "PAY_4": "repayment_status_jun",
    "PAY_5": "repayment_status_may",
    "PAY_6": "repayment_status_apr",
    "BILL_AMT1": "bill_amount_sep",
    "BILL_AMT2": "bill_amount_aug",
    "BILL_AMT3": "bill_amount_jul",
    "BILL_AMT4": "bill_amount_jun",
    "BILL_AMT5": "bill_amount_may",
    "BILL_AMT6": "bill_amount_apr",
    "PAY_AMT1": "payment_amount_sep",
    "PAY_AMT2": "payment_amount_aug",
    "PAY_AMT3": "payment_amount_jul",
    "PAY_AMT4": "payment_amount_jun",
    "PAY_AMT5": "payment_amount_may",
    "PAY_AMT6": "payment_amount_apr",
    "default payment next month": "default_next_month",
}


def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"找不到原始数据文件：{INPUT_PATH}")

    df = pd.read_excel(
        INPUT_PATH,
        sheet_name="Data",
        header=1,
    )

    expected_columns = list(COLUMN_MAPPING)
    if df.columns.tolist() != expected_columns:
        raise ValueError(
            "原始字段或字段顺序与预期不一致。\n"
            f"实际字段：{df.columns.tolist()}"
        )

    df = df.rename(columns=COLUMN_MAPPING)

    if df.shape != (30000, 25):
        raise ValueError(
            f"数据规模异常，实际为 {df.shape[0]} 行、{df.shape[1]} 列。"
        )

    if df["customer_id"].duplicated().any():
        raise ValueError("发现重复 customer_id，停止生成 CSV。")

    if not df["default_next_month"].isin([0, 1]).all():
        raise ValueError("目标变量出现 0 和 1 之外的取值。")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    # 重新读取生成的 CSV，确认导出过程中没有丢行、丢列或改变字段顺序。
    check_df = pd.read_csv(OUTPUT_PATH)
    if not df.equals(check_df):
        raise ValueError("CSV 往返校验失败，导出结果与内存数据不一致。")

    print("=== CSV 转换完成 ===")
    print(f"输入文件：{INPUT_PATH}")
    print(f"输出文件：{OUTPUT_PATH}")
    print(f"记录数：{check_df.shape[0]}")
    print(f"字段数：{check_df.shape[1]}")
    print(f"首字段：{check_df.columns[0]}")
    print(f"末字段：{check_df.columns[-1]}")
    print("重复 customer_id：0")
    print("目标变量取值：[0, 1]")
    print("CSV 往返校验：通过")


if __name__ == "__main__":
    main()
