# 1.결측치가 가장 많은 두 컬럼을 찾으시오.
# 2.첫 번째로 결측치가 많은 컬럼에서 결측치가 있는 데이터(행)를 삭제하시오.
# 3.두 번째로 결측치가 많은 컬럼을 최빈값으로 대체하시오.
# 4.'f3' 컬럼의 'gold' 값을 가진 데이터의 수를 정수형으로 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv')

# 1. 결측치가 가장 많은 두 컬럼 찾기
cols = df.isna().sum().sort_values(ascending=False).index[:2]

col1 = cols[0]   # 결측치가 가장 많은 컬럼
col2 = cols[1]   # 결측치가 두 번째로 많은 컬럼

# 2. 첫 번째로 결측치가 많은 컬럼에서 결측치가 있는 행 삭제
df = df.dropna(subset=[col1]).copy()

# 3. 두 번째로 결측치가 많은 컬럼을 최빈값으로 대체
df[col2] = df[col2].fillna(df[col2].mode().iloc[0])

# 4. f3 컬럼의 gold 값 개수 구하기
answer = int((df["f3"] == "gold").sum())

print(answer)