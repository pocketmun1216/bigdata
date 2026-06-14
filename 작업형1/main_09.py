# 1.'views' 컬럼 값이 1000 이하인 데이터(결측치 제외)를 찾으시오.
# 2.앞에서 구한 데이터 중 'f4' 컬럼의 최빈값을 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv', usecols=['views', 'f4'])

answer = df[df['views'] <= 1000]['f4'].mode().iloc[0]

print(answer)