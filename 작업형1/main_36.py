# 1.결측된 판매금액은 해당 지역의 평균 판매금액으로 결측값을 대체하시오.
# 2.각 거래마다 "판매금액"과 해당 지역의 평균 판매금액의 "차이"를 절대값으로 구하시오
# 3.각 지역에서 차이값의 평균을 구한 후, 이 값이 가장 큰 지역의 지역코드를 구하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(file_dir / "data/sales.csv")

# 1. 결측된 판매금액을 해당 지역의 평균 판매금액으로 대체
df["판매금액"] = df["판매금액"].fillna(
    df.groupby("지역코드")["판매금액"].transform("mean")
)

# 2. 각 거래마다 판매금액과 해당 지역 평균 판매금액의 차이를 절대값으로 계산
df["지역평균"] = df.groupby("지역코드")["판매금액"].transform("mean")
df["차이"] = abs(df["판매금액"] - df["지역평균"])

# 3. 각 지역별 차이값 평균을 구하고, 그 값이 가장 큰 지역코드 출력
result = df.groupby("지역코드")["차이"].mean()

answer = result.idxmax()

print(answer)