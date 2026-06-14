# 1.'f4' 컬럼 데이터에 'FJ'가 포함된 데이터를 찾으시오.
# 2.찾은 데이터 중에서 'f2' 컬럼의 평균값을 구하시오 (반올림 후 소수 둘째 자리까지 계산).

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/type1_data1.csv', usecols=['f2', 'f4'])

print(round(df.loc[df["f4"].str.contains("FJ", na=False), "f2"].mean(), 2))