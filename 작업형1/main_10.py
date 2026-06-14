# 1.결측치가 있는 행을 삭제하시오.
# 2.결측치가 삭제된 데이터를 사용하여 지역별(city) 평균을 계산하시오.
# 3.앞에서 계산한 지역별 평균 데이터에서 'f2' 컬럼 값이 가장 큰 지역을 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv')

df = df.dropna()
df = df.groupby(['city']).mean(numeric_only=True)
answer = df['f2'].idxmax()

print(answer)