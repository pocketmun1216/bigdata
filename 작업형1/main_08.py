# 1.'subscribed' 컬럼이 2024년 2월인 데이터를 찾으시오.
# 2.위에서 찾은 데이터 중 'f3' 컬럼이 gold인 데이터의 개수를 구하시오.

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv', usecols=['f3', 'subscribed'])

df['subscribed'] = pd.to_datetime(df['subscribed'])
answer = ((df['subscribed'].dt.year == 2024)
        & (df['subscribed'].dt.month == 2)
        & (df['f3'] == 'gold')).sum()

print(answer)