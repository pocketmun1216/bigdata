import pandas as pd
import numpy as np
from pathlib import Path

# 1.모든 나이(age)에 1을 더하시오
# 2.20대의 'views' 평균과 30대의 'views' 평균의 차이의 절댓값을 구하시오. (반올림 후 소수 둘째 자리까지 계산)

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "type1_data1.csv", usecols=["age", "views"])

df["age"] = df["age"] + 1

mean_20 = df.loc[(df["age"] >= 20) & (df["age"] < 30), "views"].mean()
mean_30 = df.loc[(df["age"] >= 30) & (df["age"] < 40), "views"].mean()

answer = abs(mean_20 - mean_30)

print(round(answer, 2))