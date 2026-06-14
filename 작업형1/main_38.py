# 1.각 Region과 Channel 조합별로 제품(Product) A, B의 총 판매액을 계산하시오.
# 2.제품 A의 매출 비율(A비율)을 구하시오. A비율 = (제품 A 판매액) / (제품 A 판매액 + 제품 B 판매액)
# 3.A비율 중 최댓값을 찾아 반올림하여 소수 둘째 자리까지 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "region_sales.csv")

# 1. Region, Channel 조합별 Product A, B의 총 판매액 계산
result = pd.pivot_table(
    df,
    index=["Region", "Channel"],
    columns="Product",
    values="Sales",
    aggfunc="sum",
    fill_value=0
)

print(result)

# 2. 제품 A 매출 비율 계산
result["A비율"] = result["A"] / (result["A"] + result["B"])

# 3. A비율 중 최댓값을 소수 둘째 자리까지 반올림
answer = round(result["A비율"].max(), 2)

print(answer)