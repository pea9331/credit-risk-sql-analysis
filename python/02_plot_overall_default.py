
from project_utils import load_credit_data

from project_utils import FIGURES_DIR

import matplotlib.pyplot as plt

df = load_credit_data()

default_counts=(
    df["default_next_month"]
    .value_counts()
    .sort_index()
)

labels=["Non-default","Default"]

overall_default_rate=df["default_next_month"].mean()*100

fig,ax=plt.subplots(figsize=(7,5))

bars=ax.bar(labels,default_counts.values)

ax.set_title("Overall Default Distribution")
ax.set_xlabel("Default Status")
ax.set_ylabel("Number of Customers")

ax.set_ylim(
    0,
    default_counts.max()*1.15
)

formatted_counts=[
    f"{value:,}"
    for value in default_counts.values
]

ax.bar_label(
    bars,
    labels=formatted_counts,
    padding=3
)

ax.text(0.98,
        0.95,
    f"Overall default rate: {overall_default_rate:.2f}%",
        transform=ax.transAxes,
        ha="right",
        va="top")

FIGURES_DIR.mkdir(parents=True,exist_ok=True)

output_path=FIGURES_DIR/"overall_default.png"

fig.tight_layout()

fig.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)


plt.close(fig)

print(f"Figure saved to:{output_path}")





