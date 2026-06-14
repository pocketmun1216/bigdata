# 1.결측치가 있는 데이터(행)를 제거하시오
# 2.'views' 컬럼을 'f1' 컬럼으로 나눈 값을 새로운 컬럼으로 추가하시오
# 3.새로운 컬럼 값 중 가장 큰 값을 가진 행의 age를 정수로 구하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv')

df = df.dropna().assign(new=lambda x: x["views"] / x["f1"])

print(int(df.loc[df["new"].idxmax(), "age"]))