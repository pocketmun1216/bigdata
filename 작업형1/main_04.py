# 1.'views' 컬럼의 결측 데이터를 0으로 대체하시오.
# 2.'views' 컬럼에서 상위 10번째 값을 구하시오.
# 3.'views' 컬럼에서 상위 10개의 값을 상위 10번째 값으로 대체하시오.
# 4.'views' 컬럼의 전체 합을 정수로 구하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/type1_data1.csv', usecols=["views"])

df["views"] = df["views"].fillna(0)

top10 = df["views"].nlargest(10)
top10_value = top10.min()

df.loc[top10.index, "views"] = top10_value

print(int(df["views"].sum()))