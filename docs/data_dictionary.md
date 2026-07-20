# Data Dictionary

## 1. 数据表概况

- 原始工作表：`Data`
- 记录粒度：每行代表一名信用卡客户
- 数据记录数：30,000
- 原始字段数：25
- 目标变量：`default payment next month`
- 原始数据处理原则：保留原始文件不变；未知编码与异常候选只记录，不在当前阶段猜测、删除或合并。

## 2. 字段分类说明

字段角色：

- `identifier`：记录标识
- `demographic`：人口统计属性
- `credit_limit`：信用额度
- `repayment_status`：历史还款状态
- `bill_amount`：历史账单金额
- `payment_amount`：历史实际还款金额
- `target`：目标变量

分析使用级别：

- `核心`：直接用于主要业务问题
- `辅助`：用于补充分组或解释
- `谨慎使用`：涉及敏感属性、争议解释或未知编码
- `仅检查`：主要用于唯一性或数据质量检查

## 3. 字段明细

| 原字段名 | 建议SQL字段名 | 字段角色 | 数据类型 | 业务含义 | 分析使用级别 | 已观察取值或范围 | 质量风险或备注 |
|---|---|---|---|---|---|---|---|
| ID | customer_id | identifier | integer | 客户记录编号 | 仅检查 | 1—30,000；无重复 | 用于唯一性和重复检查 |
| LIMIT_BAL | credit_limit | credit_limit | integer | 授予的信用额度，单位为新台币 | 核心 | 10,000—1,000,000 | 后续检查分布与极端值 |
| SEX | sex_code | demographic | integer | 性别编码：1=男性，2=女性 | 谨慎使用 | 1、2 | 敏感属性，不作为歧视性授信建议依据 |
| EDUCATION | education_code | demographic | integer | 教育程度编码；官方说明主要覆盖1—4 | 谨慎使用 | 0、1、2、3、4、5、6 | 0、5、6在当前说明中未明确解释 |
| MARRIAGE | marriage_code | demographic | integer | 婚姻状况编码；官方说明主要覆盖1—3 | 谨慎使用 | 0、1、2、3 | 0在当前说明中未明确解释；属于敏感属性 |
| AGE | age | demographic | integer | 年龄，单位为岁 | 辅助 | 21—79 | 后续按合理区间分组 |
| PAY_0 | repayment_status_sep | repayment_status | integer | 2005年9月还款状态 | 核心 | -2、-1、0、1、2、3、4、5、6、7、8 | -2和0需进一步确认含义 |
| PAY_2 | repayment_status_aug | repayment_status | integer | 2005年8月还款状态 | 核心 | -2、-1、0、1、2、3、4、5、6、7、8 | 同上 |
| PAY_3 | repayment_status_jul | repayment_status | integer | 2005年7月还款状态 | 核心 | -2、-1、0、1、2、3、4、5、6、7、8 | 同上 |
| PAY_4 | repayment_status_jun | repayment_status | integer | 2005年6月还款状态 | 核心 | -2、-1、0、1、2、3、4、5、6、7、8 | 同上 |
| PAY_5 | repayment_status_may | repayment_status | integer | 2005年5月还款状态 | 核心 | -2、-1、0、2、3、4、5、6、7、8 | 未出现编码1；-2和0需进一步确认 |
| PAY_6 | repayment_status_apr | repayment_status | integer | 2005年4月还款状态 | 核心 | -2、-1、0、2、3、4、5、6、7、8 | 未出现编码1；-2和0需进一步确认 |
| BILL_AMT1 | bill_amount_sep | bill_amount | integer | 2005年9月账单金额，单位为新台币 | 核心 | -165,580—964,511 | 存在负值，暂不直接认定为错误 |
| BILL_AMT2 | bill_amount_aug | bill_amount | integer | 2005年8月账单金额，单位为新台币 | 核心 | -69,777—983,931 | 同上 |
| BILL_AMT3 | bill_amount_jul | bill_amount | integer | 2005年7月账单金额，单位为新台币 | 核心 | -157,264—1,664,089 | 存在负值和较大金额，后续检查 |
| BILL_AMT4 | bill_amount_jun | bill_amount | integer | 2005年6月账单金额，单位为新台币 | 核心 | -170,000—891,586 | 存在负值，后续检查 |
| BILL_AMT5 | bill_amount_may | bill_amount | integer | 2005年5月账单金额，单位为新台币 | 核心 | -81,334—927,171 | 存在负值，后续检查 |
| BILL_AMT6 | bill_amount_apr | bill_amount | integer | 2005年4月账单金额，单位为新台币 | 核心 | -339,603—961,664 | 负值绝对值较大，后续结合业务含义检查 |
| PAY_AMT1 | payment_amount_sep | payment_amount | integer | 2005年9月实际还款金额，单位为新台币 | 核心 | 0—873,552 | 存在较大金额，后续检查分布 |
| PAY_AMT2 | payment_amount_aug | payment_amount | integer | 2005年8月实际还款金额，单位为新台币 | 核心 | 0—1,684,259 | 最大值较高，后续检查 |
| PAY_AMT3 | payment_amount_jul | payment_amount | integer | 2005年7月实际还款金额，单位为新台币 | 核心 | 0—896,040 | 存在较大金额，后续检查 |
| PAY_AMT4 | payment_amount_jun | payment_amount | integer | 2005年6月实际还款金额，单位为新台币 | 核心 | 0—621,000 | 存在较大金额，后续检查 |
| PAY_AMT5 | payment_amount_may | payment_amount | integer | 2005年5月实际还款金额，单位为新台币 | 核心 | 0—426,529 | 存在较大金额，后续检查 |
| PAY_AMT6 | payment_amount_apr | payment_amount | integer | 2005年4月实际还款金额，单位为新台币 | 核心 | 0—528,666 | 存在较大金额，后续检查 |
| default payment next month | default_next_month | target | integer | 下个月是否违约：0=未违约，1=违约 | 核心 | 0、1 | 表示实际结果，不是预测概率 |

## 4. 需要进一步确认的编码问题

1. `EDUCATION`出现当前官方说明之外的编码：0、5、6。
2. `MARRIAGE`出现当前官方说明之外的编码：0。
3. 六个`PAY_*`字段出现需要进一步确认的编码：-2、0。
4. 本阶段只记录这些问题，不自行解释、合并、删除或修改原始数据。
5. 后续在数据库清洗与业务分析阶段，为未知编码制定统一且可复现的处理规则。

## 5. 四组核心字段的区别

### 5.1 `PAY_*`与`PAY_AMT*`

`PAY_*`记录各月份的还款状态编码，用于描述客户是否按时还款以及逾期程度。`PAY_AMT*`记录各月份实际支付的金额，两者分别反映还款状态和还款金额，不能混用。

### 5.2 `BILL_AMT*`与`LIMIT_BAL`

`BILL_AMT*`记录客户在各月份形成的账单金额，可能随月份变化。`LIMIT_BAL`是金融机构授予客户的信用额度，代表可使用上限，而不是某个月实际产生的账单。

### 5.3 六个月字段的时间顺序

`PAY_0`、`BILL_AMT1`和`PAY_AMT1`对应2005年9月；`PAY_2`、`BILL_AMT2`和`PAY_AMT2`对应2005年8月。此后依次向过去排列，直到后缀6对应2005年4月。

### 5.4 目标变量的业务含义

`default payment next month`表示客户在下个月是否实际发生违约。它不是过去六个月每个月的违约状态，也不是模型给出的违约概率。

## 6. 程序化数据检查结论

程序读取到30,000条客户记录和25个字段，未发现缺失值、完全重复记录或重复客户ID。分类字段检查发现，`EDUCATION`中的0、5、6和`MARRIAGE`中的0未在当前官方说明中明确解释；六个还款状态字段还出现了需要进一步确认的-2和0。账单字段存在负值，账单和还款字段也存在较大金额，但目前没有足够依据将其直接认定为错误。原始数据保持不变，后续将在数据库阶段通过统一规则继续检查和处理。
