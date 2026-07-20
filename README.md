# Credit Risk SQL Analysis

## 信用卡客户违约风险与客群特征分析

## 项目概述

本项目基于 UCI 信用卡客户违约数据，分析不同客户特征和近期还款行为与次月违约率之间的关系。

项目以 PostgreSQL 和 SQL 为核心，完成数据表建立、导入验证、客户分组和违约率计算；使用 Python、pandas 和 matplotlib 复核关键结果并生成可视化图表。

分析重点包括近期还款状态、正数逾期月份数量、信用额度、信用额度使用率，以及近期逾期和高使用率的组合风险信号。

本项目属于描述性风险分析，目标是形成可重复运行、业务口径明确且便于解释的客户风险分层流程，而不是建立预测模型或正式信用评分。

## 项目目标

本项目主要回答以下问题：

1. 数据集整体的次月违约水平是多少？
2. 不同还款状态的客户是否具有不同的次月违约率？
3. 最近三个月出现正数逾期的月份数量是否能够区分客户风险？
4. 信用额度和信用额度使用率与次月违约率有何关系？
5. 近期正数逾期和高额度使用率结合后，能否形成更清楚的风险分层？

## 数据集说明

- 数据来源：UCI Machine Learning Repository，Default of Credit Card Clients 数据集
- 样本数量：30,000 名信用卡客户
- 字段数量：25 个
- 分析单位：每行代表一名客户
- 目标变量：`default_next_month`
  - `0`：次月未违约
  - `1`：次月违约

主要字段包括：

- 客户基本特征：年龄、性别、教育程度、婚姻状态；
- 信用额度：`credit_limit`；
- 历史还款状态：2005 年 4 月至 9 月的还款状态；
- 月度账单金额；
- 月度实际还款金额；
- 次月违约结果。

字段定义、数据来源和原始编码说明见：

- `docs/data_dictionary.md`
- `docs/data_source.md`

## 数据质量验证

数据导入 PostgreSQL 后，分别使用 SQL 和 Python 进行一致性检查：

- 数据总行数：30,000；
- 数据总列数：25；
- 唯一客户数：30,000；
- `customer_id` 重复数量：0；
- 全部字段缺失值总数：0；
- 客户编号范围：1 至 30,000；
- 目标变量仅包含 0 和 1；
- 次月未违约客户：23,364；
- 次月违约客户：6,636。

## 技术栈与工具分工

- **PostgreSQL**：存储信用卡客户数据并执行核心业务分析；
- **SQL**：完成数据验证、客户分组、违约人数和违约率计算；
- **DataGrip**：连接 PostgreSQL 并运行、调试 SQL 脚本；
- **Python / pandas**：独立读取 CSV，复核数据质量和关键分组结果；
- **matplotlib**：生成三张核心可视化图表。

## 分析流程

1. 检查原始 Excel 数据的字段、行数和异常编码；
2. 将原始数据转换为结构稳定的 CSV 文件；
3. 在 PostgreSQL 中建立原始数据表并导入数据；
4. 使用 SQL 验证导入结果和关键字段；
5. 按还款行为、信用额度和额度使用率进行客户分组；
6. 计算各组客户数、违约人数和次月违约率；
7. 使用 Python 复核 SQL 结果并生成图表；
8. 根据分析结果总结客户风险特征及解释边界。

## 关键指标定义

### 次月违约率

次月违约率定义为：

`违约客户数 / 客户总数`

其中，`default_next_month = 1` 表示客户在次月违约。

### 近期正数逾期

最近三个月的还款状态中，任一字段大于 0，定义为客户近期出现正数逾期。

由于部分非正数还款状态编码的官方含义不完整，“未出现正数逾期”不直接等同于“正常还款”。

### 正数逾期月份数量

分别判断最近三个月的还款状态是否大于 0，并将判断结果相加，得到 0 至 3 个月的正数逾期月份数量。

### 9 月信用额度使用率

`credit_utilization_sep = bill_amount_sep / credit_limit`

该指标只反映 9 月单月账单金额相对于信用额度的比例，不代表长期平均额度使用率。

### 组合风险信号

组合以下两个信号：

- 最近三个月至少出现一次正数逾期；
- 9 月信用额度使用率高于 60%。

据此将客户划分为四个互斥客群：

- 两个信号均不存在；
- 仅高额度使用率；
- 仅近期正数逾期；
- 两个信号同时存在。

## 主要分析结果

### 1. 整体违约水平

30,000 名客户中共有 6,636 人在次月违约，总体次月违约率为 **22.12%**。该结果作为后续分组比较的整体基准。

![Overall default distribution](figures/overall_default.png)

### 2. 正数逾期月份数量与次月违约率

| 最近三个月正数逾期月份数 | 客户数 | 违约人数 | 违约率 |
|---:|---:|---:|---:|
| 0 | 21,560 | 2,700 | 12.52% |
| 1 | 4,148 | 1,511 | 36.43% |
| 2 | 1,555 | 679 | 43.67% |
| 3 | 2,737 | 1,746 | 63.79% |

随着正数逾期月份数量从 0 增加到 3，客户次月违约率整体明显上升。最近三个月均出现正数逾期的客户违约率达到 **63.79%**，而没有出现正数逾期的客户违约率为 **12.52%**。

![Default rate by recent delinquency months](figures/delinquency_months_default_rate.png)

### 3. 组合风险信号分层

| 风险信号组 | 客户数 | 违约人数 | 违约率 |
|---|---:|---:|---:|
| 两个信号均不存在 | 14,043 | 1,617 | 11.51% |
| 仅高额度使用率 | 7,517 | 1,083 | 14.41% |
| 仅近期正数逾期 | 5,056 | 2,090 | 41.34% |
| 两个信号同时存在 | 3,384 | 1,846 | 54.55% |

两个信号同时存在的客户组违约率最高，为 **54.55%**；两个信号均不存在的客户组违约率最低，为 **11.51%**。

仅近期正数逾期组的违约率为 **41.34%**，明显高于仅高额度使用率组的 **14.41%**。在本数据集中，近期正数逾期比单独的高额度使用率具有更明显的风险区分能力。

![Default rate by combined risk signals](figures/combined_risk_signals.png)

## 其他 SQL 分析发现

- 最近三个月至少出现一次正数逾期的客户违约率为 46.64%，未出现正数逾期的客户违约率为 12.52%；
- 信用额度较低的客户组观察到更高的次月违约率，但该关系可能部分反映历史授信筛选，不能解释为额度直接导致违约；
- 在账单金额为正的客户中，额度使用率较高的分组总体表现出更高的违约率，但组间关系并非严格单调；
- 9 月正数还款状态编码组的违约率整体高于非正数编码组，但高编码小样本组的结果波动较大。

完整 SQL 业务问题、指标口径和解释边界见：

`docs/business_explanations.md`

## 核心业务发现

1. 近期还款行为比静态信用额度更能区分观察到的高风险客户；
2. 正数逾期不仅是否出现重要，出现的月份数量也与风险水平相关；
3. 信用额度使用率具有一定风险区分能力，但单独使用时弱于近期正数逾期；
4. 将近期逾期与高额度使用率组合，可以形成简单且可解释的客户风险分层。

## 项目限制

- 部分还款状态编码的官方含义不完整，因此没有对 `-2` 和 `0` 进行主观解释；
- 信用额度使用率仅使用 9 月账单数据，不代表长期平均使用率；
- 本项目采用描述性分组分析，没有建立预测模型，也没有进行统计显著性检验或因果推断；
- 分组结果用于识别风险特征，不应被直接视为正式信用评级规则；
- 本项目使用的是历史公开数据，结果不能直接代表当前真实信用卡客户群体。

## 项目结构

```text
credit-risk-sql-analysis/
├── README.md
├── data/
│   ├── raw/
│   │   └── default_of_credit_card_clients.xls
│   └── interim/
│       └── credit_card_clients.csv
├── docs/
│   ├── business_explanations.md
│   ├── data_dictionary.md
│   ├── data_source.md
│   └── project_brief.md
├── figures/
│   ├── overall_default.png
│   ├── delinquency_months_default_rate.png
│   └── combined_risk_signals.png
├── outputs/
│   └── raw_data_inspection.txt
├── python/
│   ├── project_utils.py
│   ├── 01_validate_data.py
│   ├── 02_plot_overall_default.py
│   ├── 03_plot_delinquency_months.py
│   └── 04_plot_combined_risk_signals.py
├── scripts/
│   ├── inspect_raw_data.py
│   └── convert_xls_to_csv.py
└── sql/
    ├── 01_create_raw_table.sql
    ├── 02_validate_import.sql
    ├── 03_overall_default_rate.sql
    ├── 04_default_rate_by_repayment_status.sql
    ├── 05_recent_delinquency_default_rate.sql
    ├── 06_default_rate_by_delinquency_months.sql
    ├── 07_default_rate_by_credit_limit.sql
    ├── 08_default_rate_by_credit_utilization.sql
    └── 09_default_rate_by_combined_risk_signals.sql
```

## 运行说明

### 1. 安装 Python 依赖

```bash
python -m pip install pandas matplotlib xlrd
```

### 2. 检查和转换原始数据

在项目根目录运行：

```bash
python scripts/inspect_raw_data.py
python scripts/convert_xls_to_csv.py
```

转换后的文件位于：

```text
data/interim/credit_card_clients.csv
```

### 3. 创建数据库表并导入数据

1. 在 PostgreSQL 中创建并连接数据库；
2. 运行 `sql/01_create_raw_table.sql`；
3. 将 `data/interim/credit_card_clients.csv` 导入 `raw.credit_card_clients`；
4. 运行 `sql/02_validate_import.sql` 验证导入结果；
5. 按编号依次运行其余 SQL 分析文件。

### 4. 运行 Python 验证和绘图脚本

在项目根目录依次运行：

```bash
python python/01_validate_data.py
python python/02_plot_overall_default.py
python python/03_plot_delinquency_months.py
python python/04_plot_combined_risk_signals.py
```

`python/project_utils.py` 是公共路径和数据读取模块，不需要单独运行。

生成的图片保存在：

```text
figures/
```

## 结论说明

本文中的违约率差异属于描述性结果，反映变量与次月违约之间的关联，不能被解释为因果关系。
