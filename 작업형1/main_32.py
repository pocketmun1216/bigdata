# 1.수학,영어,국어 점수의 합을 구하시오
# 2.합이 가장 큰 상위 10명을 찾으시오
# 3.찾은 10명의 수학 평균 점수를 구하시오. (반올림 후 정수 출력)

import pandas as pd
import numpy as np
from pathlib import Path

file_dir = Path(__file__).resolve().parent
df = pd.read_csv(f'{file_dir}/data/school_data.csv')
df = df.assign(total_score=lambda x: x['수학'] + x['영어'] + x['국어'])

top = df.nlargest(10, 'total_score')

print(round(top['수학'].mean(), 0))