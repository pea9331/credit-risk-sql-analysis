
from project_utils import load_credit_data

from project_utils import FIGURES_DIR

import matplotlib.pyplot as plt

df = load_credit_data()

## 数据处理，数据分组计算违约率


status_columns=[
    "repayment_status_sep",
    "repayment_status_aug",
    "repayment_status_jul"]

recent_status=df[status_columns]

positive_status=recent_status>0

delinquency_months=positive_status.sum(axis=1)

df["delinquency_months"]=delinquency_months

grouped=df.groupby("delinquency_months")

customer_counts=grouped.size()

default_counts=grouped["default_next_month"].sum()

default_rates=grouped["default_next_month"].mean()*100

##画图部分

fig,ax=plt.subplots(figsize=(8,5))

months_labels=[
    "0 months","1 month","2 months","3 months"]

bars=ax.bar(
    months_labels,
    default_rates.values
)

ax.set_title("Default Rate by Recent Delinquency Months")
ax.set_xlabel("Number of Delinquent Months")
ax.set_ylabel("Default Rate (%)")

ax.set_ylim(
    0,
    default_rates.max()*1.15
)

formatted_rates=[
    f"{value:.2f}%"
    for value in default_rates.values
]


ax.bar_label(
    bars,
    labels=formatted_rates,
    padding=3
)

FIGURES_DIR.mkdir(
    parents=True,
    exist_ok=True)

output_path = (
    FIGURES_DIR
    / "delinquency_months_default_rate.png"
)

fig.tight_layout()

fig.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print(f"Figure saved to: {output_path}")




