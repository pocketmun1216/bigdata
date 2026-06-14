# 1.중복 데이터를 제거하시오.
# 2.'f3' 컬럼의 결측치는 0, 'silver'는 1, 'gold'는 2, 'vip'는 3으로 변환하시오.
# 3.변환된 'f3' 컬럼의 총합을 정수형으로 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv')

df = df.drop_duplicates().copy()
df["f3"] = df["f3"].map({
    "silver": 1,
    "gold": 2,
    "vip": 3
}).fillna(0)

answer = int(df['f3'].sum(numeric_only=True))

print(answer)