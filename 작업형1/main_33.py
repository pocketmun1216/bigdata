# 1.과목에 상관없이 점수가 가장 작은 점수 25개를 찾으시오.
# 2.찾은 점수 25개의 합을 정수로 구하시오

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/school_data.csv',
                 usecols=['이름', '수학', '영어', '국어'])


df = df.melt(id_vars="이름",
             var_name="과목",
             value_name="점수",
             value_vars=['수학', '영어', '국어'])

smalles_df = df.nsmallest(25, '점수')
print(smalles_df['점수'].sum())
