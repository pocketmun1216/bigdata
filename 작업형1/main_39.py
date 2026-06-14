# 1.지역(Region)과 월(Jan,Feb,Mar)별 매출(Sales) 합계를 구하시오.
# 2.위에서 구한 결과 중, 매출 합계(Sales)가 1400을 초과하는 경우가 몇 건인지 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "monthly_sales.csv")

sales_sum = df.groupby("Region")[["Jan", "Feb", "Mar"]].sum()
answer = (sales_sum > 1400).sum().sum()
print(answer)