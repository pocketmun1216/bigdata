# 1.주어진 데이터에서 문자 자료형 컬럼을 삭제하시오.
# 2.숫자 자료형 컬럼의 결측치를 0으로 대체하시오.
# 3.각 행의 합이 3000보다 큰 값의 개수를 정수로 구하시오.
# (각 행의 합: 'age' + 'f1' + 'f2' + 'f5' + 'views'

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/type1_data1.csv')

df = df.select_dtypes(include=['number'])
df = df.fillna(0)
