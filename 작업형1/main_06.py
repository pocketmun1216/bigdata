import pandas as pd
import numpy as np
from pathlib import Path

# 1.'f3' 컬럼이 gold이면서 'f2' 컬럼이 2인 데이터를 찾으시오.
# 2.찾은 데이터에서 'f1' 컬럼의 분산을 구하시오. (반올림 후 소수 둘째 자리까지 계산)

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/type1_data1.csv', usecols=['f1', 'f2', 'f3'])

print(round(df[(df['f3'] == 'gold') & (df['f2'] == 2)]['f1'].var(), 2))