import numpy as np
import pandas as pd

# 연습용 가상 데이터입니다. 실제 회사 데이터는 사용하지 않습니다.
rows = [
    {"lot_id": "LOT-1001", "operation": "ETCH", "planned_wafers": 25, "produced_wafers": 24},
    {"lot_id": "LOT-1002", "operation": "ETCH", "planned_wafers": 25, "produced_wafers": 25},
    {"lot_id": "LOT-2001", "operation": "DEPOSIT", "planned_wafers": 25, "produced_wafers": 23},
    {"lot_id": "LOT-2002", "operation": "DEPOSIT", "planned_wafers": 25, "produced_wafers": 24},
]

production = pd.DataFrame(rows)

# 계획 수량이 0인 경우 나누기 오류 대신 NaN을 넣습니다.
production["yield_pct"] = np.where(
    production["planned_wafers"] > 0,
    production["produced_wafers"] / production["planned_wafers"] * 100,
    np.nan,
)

summary = production.groupby("operation", as_index=False).agg(
    lot_count=("lot_id", "nunique"),
    planned_total=("planned_wafers", "sum"),
    produced_total=("produced_wafers", "sum"),
    average_yield_pct=("yield_pct", "mean"),
)
summary["average_yield_pct"] = summary["average_yield_pct"].round(1)

print("공정별 가상 생산 요약")
print(summary.to_string(index=False))
