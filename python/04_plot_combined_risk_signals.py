
from project_utils import FIGURES_DIR, load_credit_data

import matplotlib.pyplot as plt

df = load_credit_data()

## 处理数据，得到两个信号


## 按照两个信号，分成四个组

status_columns=[
    "repayment_status_sep",
    "repayment_status_aug",
    "repayment_status_jul"]

recent_status=df[status_columns]

positive_status=recent_status>0

recent_delinquency=positive_status.any(axis=1)

high_utilization =(df["bill_amount_sep"] / df["credit_limit"]>0.6)

df["risk_group"]="Neither signal"

df.loc[
    high_utilization & ~recent_delinquency,
    "risk_group"
] = "High utilization only"

df.loc[
    recent_delinquency & ~high_utilization,
    "risk_group"
] = "Recent delinquency only"

df.loc[
    recent_delinquency & high_utilization,
    "risk_group"
] = "Both signals"

group_order = [
    "Neither signal",
    "High utilization only",
    "Recent delinquency only",
    "Both signals"
]

## 算出每一组的违约概率

summary=(
df.groupby("risk_group")["default_next_month"]
   .agg(
    customer_count="size",
    default_count="sum",
    default_rate="mean"
)
    .reindex(group_order)
    .reset_index()
)

summary["default_rate"]=summary["default_rate"]*100

##画图部分

plot_labels = [
    "Neither\nsignal",
    "High utilization\nonly",
    "Recent delinquency\nonly",
    "Both\nsignals"
]

fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.bar(
    plot_labels,
    summary["default_rate"].values
)

ax.set_title("Default Rate by Combined Risk Signals")
ax.set_xlabel("Risk Signal Group")
ax.set_ylabel("Default Rate (%)")

ax.set_ylim(
    0,
    summary["default_rate"].max() * 1.15
)

formatted_rates = [
    f"{value:.2f}%"
    for value in summary["default_rate"]
]

ax.bar_label(
    bars,
    labels=formatted_rates,
    padding=3
)


FIGURES_DIR.mkdir(
    parents=True,
    exist_ok=True
)

output_path = FIGURES_DIR / "combined_risk_signals.png"

fig.tight_layout()

fig.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print(f"Figure saved to: {output_path}")
















